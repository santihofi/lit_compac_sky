#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Santiago Hofwimmer
# SPDX-License-Identifier: Apache-2.0 WITH SHL-2.1
"""Intersect nominal widened-network DC codes with bare and receiver-loaded speed."""
import argparse
import json
from pathlib import Path
import numpy as np
import pandas as pd
import yaml
from check_chipify_results import audit
from check_core_ac_capture import check_curve

ROOT = Path(__file__).resolve().parents[1]
evidence = ROOT / "doc/porting/evidence"
parser = argparse.ArgumentParser(description=__doc__)
mode = parser.add_mutually_exclusive_group()
mode.add_argument("--ss-bias", action="store_true")
mode.add_argument("--pair-calibration", action="store_true")
mode.add_argument("--pair-global", action="store_true")
mode.add_argument("--compact-ladder", action="store_true")
mode.add_argument("--switch-copies", type=int, choices=[3, 4])
args = parser.parse_args()
all_points = args.pair_global or args.compact_ladder or bool(args.switch_copies)
project_name = (f"sky_input2_compact_sw{args.switch_copies}_ac" if args.switch_copies else
                "sky_input2_compact_ladder" if args.compact_ladder else
                "sky_input2_pair_global_ac" if args.pair_global else
                "sky_input2_pair_calibration_ac" if args.pair_calibration else
                "sky_input2_trim_ss_bias_ac" if args.ss_bias else "sky_input2_quiet_range14_ac")
project = ROOT / "verification/porting" / project_name
if args.switch_copies:
    vector_name = f"sky_input2_compact_codes_sw{args.switch_copies}"
    baseline = pd.read_csv(evidence / f"sky_compact_codes_sw{args.switch_copies}.csv")
elif all_points:
    baseline = pd.concat([pd.read_csv(evidence / f"sky_input2_pair_{name}.csv")
                          for name in ["global_codes", "bias"]], ignore_index=True)
    baseline = baseline.drop_duplicates(["corner_mos", "temp", "vdd", "bias_factor", "gcode"])
else:
    baseline = pd.read_csv(evidence / ("sky_input2_pair_calibration.csv" if args.pair_calibration else
                                     "sky_trim_ss_bias.csv" if args.ss_bias else "sky_quiet_range14.csv"))
nominal = baseline[baseline.dc_screen_pass]
if not all_points:
    nominal = nominal[(nominal.temp == 27) & (nominal.vdd == 1.5)]
setting = ["corner_mos", "temp", "vdd", "gcode", "bias_factor"]
expected = set(map(tuple, nominal[setting].to_numpy()))
frames, audits, waves = [], {}, {}
folder = "points" if all_points else "nominal"
for sheet in sorted((project / "datasheets" / folder).glob("*.yaml")):
    out = project / "out" / sheet.stem
    audits[sheet.name] = audit(sheet, out, False)
    data = pd.read_csv(out / "simulation_results.csv", dtype={"run_id": str})
    params = yaml.safe_load(sheet.read_text())["parameters"]
    if args.switch_copies:
        vector_sheet = project.parent / vector_name / "datasheets/pvt" / sheet.name
        vector_params = yaml.safe_load(vector_sheet.read_text())["parameters"]
        assert {**vector_params, "gcode": params["gcode"]} == params, sheet
    for key, allowed in params.items():
        if allowed == "range(1)":
            allowed = [0]
        assert isinstance(allowed, list) and set(data[key]) == set(allowed), (sheet, key)
    meta = json.loads(max((out / "history").glob("*.meta.json"), key=lambda p: p.stat().st_mtime).read_text())
    directory = Path(meta["analysis_dirs"]["ac"])
    if not directory.is_absolute():
        directory = out / directory
    for _, row in data.iterrows():
        prior = nominal[nominal[setting].eq(row[setting]).all(axis=1)]
        assert len(prior) == 1
        for key in (params.keys() & set(prior.columns) if args.switch_copies else params):
            value = prior.iloc[0][key]
            assert row[key] == value, (sheet, key)
        metrics = ["k100", "k10", "compr", "idd", "tail_gate_v"]
        if not args.switch_copies:
            metrics.append("tail_ratio")
        for metric in ([] if args.compact_ladder else metrics):
            assert np.isclose(row[metric], prior.iloc[0][metric], rtol=.001 if args.switch_copies else 1e-5, atol=1e-12), (sheet, metric)
        for tb, prefix in [("ac", ""), ("fanout", "loaded_")]:
            wave = pd.read_csv(directory / f"run_{row.run_id}__{tb}.csv")
            for n in [1, 2]:
                check_curve(wave, f"ac{n}.gd", row[f"{prefix}acgain_in{n}"], row[f"{prefix}bw_in{n}_mhz"])
            waves[f"{sheet.stem}_{tb}_{row.run_id}"] = wave.to_numpy()
            waves["columns"] = wave.columns.to_numpy(dtype=str)
    frames.append(data)
data = pd.concat(frames, ignore_index=True)
assert len(data) == len(expected) and set(map(tuple, data[setting].to_numpy())) == expected
if all_points:
    references = pd.read_csv(evidence / "input2_ihp_screen_reference.csv")
    join = ["corner_mos", "temp", "vdd"]
    assert len(references) == 10
else:
    references = pd.read_csv(evidence / "input2_quiet_corners_matched.csv")
    join = ["corner_mos"]
    assert len(references) == 5
columns = join + ["matched_corner"] + [c for c in references if c.startswith("ihp_")]
data = data.merge(references[columns], on=join, how="left", validate="many_to_one").copy()
assert data.matched_corner.notna().all()
data["gain_error_percent"] = 100 * (data.k100.abs() / 10 - 1)
data["joint_dc_bare_loaded_bw_screen"] = (
    data.k100.between(-10.1, -9.9) & data.compr.between(.96758, 1.03242) &
    data.tail_gate_v.between(0, data.vdd))
for n in [1, 2]:
    data[f"bare_bw{n}_ratio_ihp"] = data[f"bw_in{n}_mhz"] / data[f"ihp_bw_in{n}_mhz_bare"]
    data[f"loaded_bw{n}_ratio_ihp"] = data[f"loaded_bw_in{n}_mhz"] / data[f"ihp_bw_in{n}_mhz"]
    data["joint_dc_bare_loaded_bw_screen"] &= data[f"bare_bw{n}_ratio_ihp"].ge(1) & data[f"loaded_bw{n}_ratio_ihp"].ge(1)
if args.ss_bias:
    replay = pd.read_csv(evidence / "sky_quiet_trim_corners.csv")
    replay = replay[(replay.corner_mos == "ss") & (replay.trim_family == "2p85")]
    for _, row in data[data.bias_factor == 1].iterrows():
        prior = replay[replay.gcode == row.gcode]
        assert len(prior) == 1
        for metric in ["bw_in1_mhz", "bw_in2_mhz", "loaded_bw_in1_mhz", "loaded_bw_in2_mhz"]:
            assert np.isclose(row[metric], prior.iloc[0][metric], rtol=1e-5, atol=1e-12), metric
coverage = [{"corner_mos": corner,
             "feasible_codes": sorted(set(map(int, group.loc[group.joint_dc_bare_loaded_bw_screen, "gcode"]))),
             "feasible_settings": group.loc[group.joint_dc_bare_loaded_bw_screen,
                 (["temp", "vdd", "gcode", "bias_factor"] if all_points else ["gcode", "bias_factor"])].to_dict("records")}
            for corner, group in data.groupby("corner_mos")]
summary = {"audits": audits, "coverage": coverage, "anchored_curves": 4 * len(data),
           "dc_replay": "changed resistor topology, DC remeasured" if args.compact_ladder else "pass", "gain_tolerance_percent": 1, "gain_tolerance_status": "provisional",
           "full_spec_coverage": "unverified", "scope": ("ten PVT screen points" if all_points else "SS at 27 C and 1.5 V" if args.ss_bias or args.pair_calibration else "five nominal MOS corners") +
                    ", identical receiver input 1 with 25 fF wire"}
if all_points:
    point_results = []
    for key, group in data.groupby(["corner_mos", "temp", "vdd"]):
        passing = group[group.joint_dc_bare_loaded_bw_screen]
        point_results.append(dict(corner_mos=key[0], temp=int(key[1]), vdd=float(key[2]),
                                  tested_settings=len(group),
                                  passing_settings=passing[["gcode", "bias_factor"]].to_dict("records")))
    if args.switch_copies:
        measured = set(map(tuple, data[join].to_numpy()))
        for corner, temp, vdd in references[join].itertuples(index=False, name=None):
            if (corner, temp, vdd) not in measured:
                point_results.append(dict(corner_mos=corner, temp=temp, vdd=vdd, tested_settings=0,
                                          passing_settings=[], reason="no DC code at sampled bias"))
    summary["coverage"] = point_results
    summary["joint_points"] = sum(bool(x["passing_settings"]) for x in point_results)
stem = evidence / (project_name if args.switch_copies else
                   "sky_input2_compact_ladder" if args.compact_ladder else
                   "sky_input2_pair_global_ac" if args.pair_global else
                   "sky_input2_pair_calibration_ac" if args.pair_calibration else
                   "sky_trim_ss_bias_ac" if args.ss_bias else "sky_quiet_range14_ac")
data.to_csv(stem.with_suffix(".csv"), index=False)
stem.with_name(stem.name + "_summary.json").write_text(json.dumps(summary, indent=2) + "\n")
np.savez_compressed(stem.with_name(stem.name + "_waveforms.npz"), **waves)
print(data[["corner_mos", "gcode", "bias_factor", "bw_in2_mhz", "loaded_bw_in2_mhz",
            "bare_bw2_ratio_ihp", "loaded_bw2_ratio_ihp", "joint_dc_bare_loaded_bw_screen"]].to_string(index=False))
print(json.dumps(summary["coverage"], indent=2))
