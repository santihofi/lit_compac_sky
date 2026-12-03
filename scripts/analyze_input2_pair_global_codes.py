#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Santiago Hofwimmer
# SPDX-License-Identifier: Apache-2.0 WITH SHL-2.1
"""Audit the global smaller-pair code sweep and preserve joint DC feasibility."""
import argparse
import itertools
import json
from pathlib import Path
import numpy as np
import pandas as pd
import yaml
from check_chipify_results import audit

ROOT = Path(__file__).resolve().parents[1]
evidence = ROOT / "doc/porting/evidence"
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--bias", action="store_true")
args = parser.parse_args()
name = "sky_input2_pair_bias" if args.bias else "sky_input2_pair_global_codes"
project = ROOT / "verification/porting" / name
folder = "bias" if args.bias else "codes"
frames, reports = [], {}
for sheet in sorted((project / "datasheets" / folder).glob("*.yaml")):
    out = project / "out" / sheet.stem
    reports[sheet.name] = audit(sheet, out, False)
    data = pd.read_csv(out / "simulation_results.csv")
    params = yaml.safe_load(sheet.read_text())["parameters"]
    values = [[0] if v == "range(1)" else v for v in params.values()]
    expected = set(itertools.product(*values))
    assert len(data) == len(expected)
    assert set(map(tuple, data[list(params)].to_numpy())) == expected
    frames.append(data)
data = pd.concat(frames, ignore_index=True)
keys = ["corner_mos", "temp", "vdd", "bias_factor", "gcode"]
if args.bias:
    prior = pd.read_csv(evidence / "sky_input2_pair_global_codes.csv").set_index(keys)
    control = data[data.bias_factor == 1].set_index(keys)
    prior = prior.loc[control.index]
else:
    prior = pd.read_csv(evidence / "sky_input2_pair_trim_range.csv")
    prior = prior[prior.rtrim_scale == 1.7].set_index(keys)
    control = data[data.gcode.isin([0, 31])].set_index(keys)
assert len(data) == (60 if args.bias else 320) and len(prior) == len(control) == 20
assert not data.duplicated(keys).any()
for key, value in {"pair_scale": 2/3, "power_m": 6, "rbase_scale": .8,
                   "rtrim_scale": 1.7, "trim_family": "2p85",
                   "load_family": "1p41", "replica_tracks_signal": 0}.items():
    assert data[key].eq(value).all(), key
assert set(control.index) == set(prior.index)
for key, previous in prior.iterrows():
    for metric in ["k100", "k10", "compr", "idd", "tail_gate_v", "tail_ratio"]:
        assert np.isclose(control.loc[key, metric], previous[metric], rtol=1e-5, atol=1e-12), (key, metric)
data["gain_error_percent"] = 100 * (data.k100.abs() / 10 - 1)
data["dc_screen_pass"] = (data.gain_error_percent.abs().le(1) &
                         data.compr.between(.96758, 1.03242) &
                         data.tail_gate_v.between(0, data.vdd))
coverage = []
for key, group in data.groupby(keys[:-1]):
    if not args.bias:
        assert sorted(group.gcode) == list(range(32))
    coverage.append(dict(zip(keys[:-1], key),
                         dc_feasible_codes=sorted(map(int, group.loc[group.dc_screen_pass, "gcode"])),
                         gain_feasible_codes=sorted(map(int, group.loc[group.gain_error_percent.abs().le(1), "gcode"]))))
summary = dict(audits=reports, coverage=coverage, control_replay="pass", unchanged_controls=20,
               covered_points=len({(x["corner_mos"], x["temp"], x["vdd"]) for x in coverage if x["dc_feasible_codes"]}),
               gain_tolerance_percent=1, gain_tolerance_status="provisional",
               full_spec_coverage="unverified",
               scope=("four nominal points at three sampled current factors" if args.bias else "ten operating points") + ", one global geometry, joint gain/shape/rail screen only")
stem = evidence / name
data.to_csv(stem.with_suffix(".csv"), index=False)
stem.with_name(stem.name + "_summary.json").write_text(json.dumps(summary, indent=2) + "\n")
print(json.dumps(coverage, indent=2))
