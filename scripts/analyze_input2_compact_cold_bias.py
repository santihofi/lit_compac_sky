#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Santiago Hofwimmer
# SPDX-License-Identifier: Apache-2.0 WITH SHL-2.1
"""Audit the cold TT gain floor and repeat the three vector controls."""
import itertools
from pathlib import Path

import numpy as np
import pandas as pd
import yaml

from check_chipify_results import audit

root = Path(__file__).resolve().parents[1]
project = root / "verification/porting/sky_input2_compact_cold_bias"
evidence = root / "doc/porting/evidence"
sheet = project / "datasheets/cold.yaml"
audit(sheet, project / "out", False)
data = pd.read_csv(project / "out/simulation_results.csv")
params = yaml.safe_load(sheet.read_text())["parameters"]
expected = list(itertools.product(*[[0] if v == "range(1)" else v for v in params.values()]))
assert len(data) == len(expected) and set(map(tuple, data[list(params)].values)) == set(expected)
keys = ["switch_copies", "corner_mos", "vdd", "temp", "bias_factor", "gcode"]
prior = pd.read_csv(evidence / "sky_compact_codes_sw3.csv")
controls = data.merge(prior, on=keys, validate="one_to_one", suffixes=("", "_vector"))
assert len(controls) == 3
for metric in ["k100", "k10", "compr", "tail_gate_v", "idd"]:
    assert np.allclose(controls[metric], controls[metric + "_vector"], rtol=.001)
data["dc_screen_pass"] = data.k100.between(-10.1, -9.9) & data.compr.between(.96758, 1.03242) & data.tail_gate_v.between(0, data.vdd)
data.to_csv(evidence / "sky_compact_cold_bias.csv", index=False)
print(f"{int(data.dc_screen_pass.sum())} passing settings in {len(data)} cases")
