#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Santiago Hofwimmer
# SPDX-License-Identifier: Apache-2.0 WITH SHL-2.1
"""Check all trim-switch controls against the original geometry at the same PVT."""
import argparse
import itertools
import json
from pathlib import Path
import numpy as np
import pandas as pd
import yaml
from check_chipify_results import audit
from check_core_ac_capture import check_curve

root = Path(__file__).resolve().parents[1]
ev = root / "doc/porting/evidence"
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--compact-ladder", action="store_true")
args = parser.parse_args()
name = "input2_compact_switches" if args.compact_ladder else "input2_trim_switch_copies"
project = root / "verification/porting" / ("sky_" + name)
original = project.parent / ("sky_input2_compact_ladder" if args.compact_ladder else "sky_input2_pair_global_ac")
refs = pd.read_csv(ev / "input2_ihp_screen_reference.csv")
frames, waves = [], {}
for sheet in sorted((project / "datasheets/points").glob("*.yaml")):
    out = project / "out" / sheet.stem
    audit(sheet, out, False)
    data = pd.read_csv(out / "simulation_results.csv", dtype={"run_id": str})
    spec = yaml.safe_load(sheet.read_text())["parameters"]
    keys = list(spec)
    values = [[0] if v == "range(1)" else v for v in spec.values()]
    expected = set(itertools.product(*values))
    assert len(data) == len(expected) and set(map(tuple, data[keys].values)) == expected
    previous = pd.read_csv(original / "out" / sheet.stem / "simulation_results.csv").set_index("gcode")
    directory = Path(json.loads((out / "simulation_results.meta.json").read_text())["analysis_dirs"]["ac"])
    for _, row in data.iterrows():
        prior = previous.loc[row.gcode]
        for k in set(keys) - {"switch_copies", "gcode"}:
            assert row[k] == prior[k], (sheet, k)
        for test, prefix in [("ac", ""), ("fanout", "loaded_")]:
            wave = pd.read_csv(out / directory / f"run_{row.run_id}__{test}.csv")
            for n in [1, 2]:
                check_curve(wave, f"ac{n}.gd", row[f"{prefix}acgain_in{n}"], row[f"{prefix}bw_in{n}_mhz"])
            waves[f"{sheet.stem}_{test}_{row.run_id}"] = wave.to_numpy()
            waves["columns"] = wave.columns.to_numpy(dtype=str)
        if row.switch_copies == 6:
            for k in ["k100", "k10", "compr", "idd", "tail_gate_v", "tail_ratio",
                      "bw_in1_mhz", "bw_in2_mhz", "loaded_bw_in1_mhz", "loaded_bw_in2_mhz"]:
                assert np.isclose(row[k], prior[k], rtol=1e-5, atol=1e-12), (sheet, k)
    frames.append(data)
data = pd.concat(frames, ignore_index=True).merge(refs, on=["corner_mos", "temp", "vdd"], validate="many_to_one").copy()
assert len(data) == (21 if args.compact_ladder else 6)
assert (data.switch_copies == 6).sum() == (7 if args.compact_ladder else 3)
data["gain_error_percent"] = 100 * (data.k100.abs()/10 - 1)
data["dc_screen_pass"] = data.gain_error_percent.abs().le(1) & data.compr.between(.96758, 1.03242) & data.tail_gate_v.between(0, data.vdd)
data["joint_screen_pass"] = data.dc_screen_pass
for n in [1, 2]:
    data["joint_screen_pass"] &= (data[f"bw_in{n}_mhz"] >= data[f"ihp_bw_in{n}_mhz_bare"]) & (data[f"loaded_bw_in{n}_mhz"] >= data[f"ihp_bw_in{n}_mhz"])
data.to_csv(ev / (name + ".csv"), index=False)
np.savez_compressed(ev / (name + "_waveforms.npz"), **waves)
print(data[["corner_mos","gcode","switch_copies","gain_error_percent","compr","bw_in2_mhz","loaded_bw_in2_mhz","joint_screen_pass"]].to_string(index=False))
