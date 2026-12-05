#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Santiago Hofwimmer
# SPDX-License-Identifier: Apache-2.0 WITH SHL-2.1
"""Validate the code axis and compare swept gain with isolated operating points."""
import argparse
import itertools
import json
from pathlib import Path
import numpy as np
import pandas as pd
import yaml
from check_chipify_results import audit

root = Path(__file__).resolve().parents[1]
base = root / "verification/porting"
ev = root / "doc/porting/evidence"
project = base / "sky_input2_compact_code_vectors"
parser = argparse.ArgumentParser(description=__doc__)
mode = parser.add_mutually_exclusive_group()
mode.add_argument("--switch-copies", type=int, choices=[3,4])
mode.add_argument("--pilot", action="store_true")
args = parser.parse_args()
if args.switch_copies:
    project = base / f"sky_input2_compact_codes_sw{args.switch_copies}"
sheets = [project / "datasheets/pilot.yaml"] if args.pilot else sorted((project / "datasheets/pvt").glob("*.yaml"))
frames = []
for sheet in sheets:
    out = project / "out" if args.pilot else project / "out" / sheet.stem
    audit(sheet, out, True)
    meta = json.loads((out / "simulation_results.meta.json").read_text())
    rows = pd.read_csv(out / "simulation_results.csv", dtype={"run_id": str})
    params = yaml.safe_load(sheet.read_text())["parameters"]
    expected = set(itertools.product(*[[0] if v == "range(1)" else v for v in params.values()]))
    assert len(rows) == len(expected) and set(map(tuple, rows[list(params)].values)) == expected
    for _, row in rows.iterrows():
        wave = pd.read_csv(out / meta["analysis_dirs"]["dc"] / f"run_{row.run_id}__codes.csv")
        assert np.array_equal(wave.sweep, np.arange(32))
        assert np.allclose(wave.k100 / wave.k10, wave.compr, rtol=1e-6)
        for k in ["corner_mos", "temp", "vdd", "bias_factor"]:
            wave[k] = row[k]
        if args.switch_copies:
            assert row.switch_copies == args.switch_copies
            wave["switch_copies"] = row.switch_copies
        frames.append(wave.rename(columns={"sweep": "gcode", "gate": "tail_gate_v", "current": "idd"}))
data = pd.concat(frames, ignore_index=True)
keys = ["corner_mos","temp","vdd","bias_factor","gcode"]
assert len(data) == (32 if args.pilot else 416 if args.switch_copies else 1440) and not data.duplicated(keys).any()
if args.pilot:
    previous = pd.read_csv(base / "sky_input2_compact_ladder/out/ff_27C_1500mV_bias_0p9/simulation_results.csv")
elif args.switch_copies:
    previous = pd.read_csv(ev / "input2_compact_switches.csv")
    previous = previous[previous.switch_copies == args.switch_copies]
else:
    previous = pd.read_csv(ev / "sky_input2_compact_ladder.csv")
    previous = previous[previous.bias_factor == .9]
controls = data.merge(previous, on=keys, validate="one_to_one", suffixes=("", "_op"))
assert len(controls) == len(previous)
err = {}
for metric in ["k100", "k10", "compr", "tail_gate_v", "idd"]:
    err[metric] = float((controls[metric]/controls[metric + "_op"] - 1).abs().max())
# Reject disagreement large enough to affect the interpretation of the sweep.
assert max(err.values()) < .001, err
data["dc_screen_pass"] = data.k100.between(-10.1,-9.9) & data.compr.between(.96758,1.03242) & data.tail_gate_v.between(0,data.vdd)
coverage = []
for point, rows in data.groupby(keys[:4]):
    coverage.append(dict(zip(keys[:4], point), feasible_codes=sorted(map(int, rows.loc[rows.dc_screen_pass, "gcode"]))))
stem = ev / (f"sky_compact_codes_sw{args.switch_copies}" if args.switch_copies else "sky_compact_code_pilot" if args.pilot else "sky_compact_codes_pvt")
data.to_csv(stem.with_suffix(".csv"), index=False)
report = dict(expected_points=len(coverage), cases=len(data), matched_op_controls=len(controls),
              maximum_relative_error_vs_op=err, coverage=coverage,
              points_with_dc_code=sum(bool(point["feasible_codes"]) for point in coverage),
              distinct_pvt_points=int(data[keys[:3]].drop_duplicates().shape[0]),
              distinct_pvt_with_dc_code=int(data.loc[data.dc_screen_pass, keys[:3]].drop_duplicates().shape[0]),
              scope="provisional DC gain, shape and rail window, ideal bias at the indicated factor")
stem.with_name(stem.name + "_summary.json").write_text(json.dumps(report, indent=2) + "\n")
print(report)
