#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Santiago Hofwimmer
# SPDX-License-Identifier: Apache-2.0 WITH SHL-2.1
"""Compare compact-bank geometry splits at cold TT and hot FS against controls."""
import argparse
import itertools
import json
from pathlib import Path

import numpy as np
import pandas as pd
import yaml

from check_chipify_results import audit
from check_core_ac_capture import check_curve

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("experiment", choices=["range", "switch_length"])
args = parser.parse_args()
root = Path(__file__).resolve().parents[1]
project = root / "verification/porting" / f"sky_input2_compact_{args.experiment}"
evidence = root / "doc/porting/evidence"
frames, waves = [], {}
for sheet in sorted((project / "datasheets/points").glob("*.yaml")):
    out = project / "out" / sheet.stem
    audit(sheet, out, False)
    data = pd.read_csv(out / "simulation_results.csv", dtype={"run_id": str})
    params = yaml.safe_load(sheet.read_text())["parameters"]
    expected = list(itertools.product(*[[0] if v == "range(1)" else v for v in params.values()]))
    assert len(data) == len(expected) and set(map(tuple, data[list(params)].values)) == set(expected)
    if args.experiment == "switch_length":
        meta = json.loads((out / "simulation_results.meta.json").read_text())
        for row in data.itertuples():
            for tb, prefix in [("ac", ""), ("fanout", "loaded_")]:
                wave = pd.read_csv(out / meta["analysis_dirs"]["ac"] / f"run_{row.run_id}__{tb}.csv")
                for n in [1, 2]:
                    check_curve(wave, f"ac{n}.gd", getattr(row, f"{prefix}acgain_in{n}"), getattr(row, f"{prefix}bw_in{n}_mhz"))
                waves[f"{sheet.stem}_{tb}_{row.run_id}"] = wave.to_numpy()
                waves["columns"] = wave.columns.to_numpy(dtype=str)
    frames.append(data)
data = pd.concat(frames, ignore_index=True)
keys = ["corner_mos", "vdd", "temp", "bias_factor", "switch_copies", "gcode"]
control = data[data.rbase_scale == .8] if args.experiment == "range" else data[data.switch_n_l == .35]
prior = pd.read_csv(evidence / "sky_compact_codes_sw3.csv")
control = control.merge(prior, on=keys, suffixes=("", "_ref"), validate="one_to_one")
assert len(data) == 12 and len(control) == 4
for metric in ["k100", "k10", "compr", "tail_gate_v", "idd"]:
    assert np.allclose(control[metric], control[metric + "_ref"], rtol=.001)
data["dc_screen_pass"] = data.k100.between(-10.1, -9.9) & data.compr.between(.96758, 1.03242) & data.tail_gate_v.between(0, data.vdd)
if waves:
    refs = pd.read_csv(evidence / "input2_ihp_pvt_reference.csv")
    data = data.merge(refs, on=keys[:3], validate="many_to_one")
    assert len(data) == 12
    data["joint_screen_pass"] = data.dc_screen_pass
    for n in [1, 2]:
        data["joint_screen_pass"] &= (data[f"bw_in{n}_mhz"] >= data[f"ihp_bw_in{n}_mhz_bare"]) & (data[f"loaded_bw_in{n}_mhz"] >= data[f"ihp_bw_in{n}_mhz"])
    np.savez_compressed(evidence / f"{project.name}_waveforms.npz", **waves)
data.to_csv(evidence / f"{project.name}.csv", index=False)
print(data[keys + ["k100", "compr", "dc_screen_pass"] + (["switch_n_l", "joint_screen_pass"] if waves else ["rbase_scale", "rtrim_scale"])].to_string(index=False))
