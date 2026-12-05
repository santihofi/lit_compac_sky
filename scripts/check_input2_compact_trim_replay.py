#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Santiago Hofwimmer
# SPDX-License-Identifier: Apache-2.0 WITH SHL-2.1
"""Compare the drawn compact bank with its transistor-level reference at nominal FF."""
import json
from pathlib import Path
import numpy as np
import pandas as pd
import yaml
from check_chipify_results import audit, RESERVED
from check_core_ac_capture import check_curve

root = Path(__file__).resolve().parents[1]
base = root / "verification/porting"
project = base / "sky_input2_compact_trim_schematic"
sheet = project / "datasheets/replay.yaml"
out = project / "out"
audit(sheet, out, True)
reference = base / "sky_input2_compact_ladder/out/ff_27C_1500mV_bias_0p9"
def readcase(folder):
    data = pd.read_csv(folder / "simulation_results.csv", dtype={"run_id": str})
    assert len(data) == 1
    return data.iloc[0]
source, drawn = readcase(reference), readcase(out)
spec = yaml.safe_load(sheet.read_text())
for key in spec["parameters"]:
    assert drawn[key] == source[key], key
metrics = {}
for test in spec["tests"].values():
    for key in set(test) - RESERVED:
        assert np.isclose(drawn[key], source[key], rtol=1e-5, atol=1e-9), (key, source[key], drawn[key])
        metrics[key] = {"reference": source[key], "drawn": drawn[key]}
waves = {}
for tb, prefix in [("ac", ""), ("fanout", "loaded_")]:
    for tag, folder, row in [("source",reference,source),("drawn",out,drawn)]:
        meta = json.loads((folder / "simulation_results.meta.json").read_text())
        wave = pd.read_csv(folder / meta["analysis_dirs"]["ac"] / f"run_{row.run_id}__{tb}.csv")
        for n in [1,2]:
            check_curve(wave, f"ac{n}.gd", row[f"{prefix}acgain_in{n}"], row[f"{prefix}bw_in{n}_mhz"])
        waves[tag] = wave
    assert list(waves["source"]) == list(waves["drawn"])
    for column in waves["source"]:
        assert np.allclose(waves["source"][column], waves["drawn"][column], rtol=1e-5, atol=1e-7), (tb,column)
evidence = root / "doc/porting/evidence/compact_trim_schematic_replay.json"
report = dict(scope="FF 27 C 1.5 V code 14 ideal bias factor 0.9", scalar_replays=len(metrics),
              matched_transfer_curves=4, measurements=dict(sorted(metrics.items())))
evidence.write_text(json.dumps(report,indent=2)+"\n")
print(report["scope"], len(metrics), "scalar replays")
