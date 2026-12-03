#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Santiago Hofwimmer
# SPDX-License-Identifier: Apache-2.0 WITH SHL-2.1
"""Test local code/current calibration at the four uncovered nominal corners."""
import json
from pathlib import Path
import pandas as pd
import yaml

ROOT = Path(__file__).resolve().parents[1]
source = ROOT / "verification/porting/sky_input2_pair_global_codes"
target = ROOT / "verification/porting/sky_input2_pair_bias"
data = pd.read_csv(ROOT / "doc/porting/evidence/sky_input2_pair_global_codes.csv")
(target / "tb").mkdir(parents=True, exist_ok=True)
(target / "datasheets/bias").mkdir(parents=True, exist_ok=True)
(target / "tb/replica.spice").write_text((source / "tb/replica.spice").read_text())
header = "# SPDX-FileCopyrightText: 2026 Santiago Hofwimmer\n# SPDX-License-Identifier: Apache-2.0 WITH SHL-2.1\n"
for corner in ["ff", "fs", "sf", "tt"]:
    group = data[(data.corner_mos == corner) & (data.temp == 27)]
    assert not group.dc_screen_pass.any()
    best = int(group.loc[group.gain_error_percent.abs().idxmin(), "gcode"])
    codes = list(range(max(0, best - 2), min(32, best + 3)))
    path = source / f"datasheets/codes/range_{corner}_27C_1500mV.yaml"
    sheet = yaml.safe_load(path.read_text())
    sheet["parameters"].update(gcode=codes, bias_factor=[.9, .95, 1.])
    (target / "datasheets/bias" / path.name).write_text(header + yaml.safe_dump(sheet, sort_keys=False))
(target / "settings.json").write_text(json.dumps({"num_cores": 4, "sim_timeout_sec": 600}) + "\n")
(target / "README.md").write_text("""# Smaller-pair nominal bias calibration

Keep global trim factor 1.7, fixed-load factor 0.8 and pair scale 2/3.
Test five codes around the preceding nearest-gain code at current factors 0.9, 0.95 and 1.
The four uncovered nominal corners are FF, FS, SF and TT.
The sixty cases include twenty factor-one controls.
This local search does not exhaust current values or gain codes at changed current.
Both ideal reference currents scale together, with no physical bias DAC qualification.
""")
