#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Santiago Hofwimmer
# SPDX-License-Identifier: Apache-2.0 WITH SHL-2.1
"""Measure the compact bank's low and high code endpoints as fixed loads shrink."""
from pathlib import Path
import shutil
import yaml

root = Path(__file__).resolve().parents[1] / "verification/porting"
source = root / "sky_input2_compact_switches"
target = root / "sky_input2_compact_range"
(target / "tb").mkdir(parents=True, exist_ok=True)
(target / "datasheets/points").mkdir(parents=True, exist_ok=True)
shutil.copyfile(source / "settings.json", target / "settings.json")
shutil.copyfile(source / "tb/replica.spice", target / "tb/replica.spice")
header = "# SPDX-FileCopyrightText: 2026 Santiago Hofwimmer\n# SPDX-License-Identifier: Apache-2.0 WITH SHL-2.1\n"
for name, codes in [("tt_0C_1450mV_bias_0p85", [0, 3]), ("fs_80C_1450mV_bias_0p9", [28, 31])]:
    path = root / "sky_input2_compact_ladder/datasheets/points" / (name + ".yaml")
    for fixed, trim in [(0.8, 1.7), (0.72, 1.82), (0.66, 1.90)]:
        sheet = yaml.safe_load(path.read_text())
        sheet["parameters"].update(gcode=codes, switch_copies=[3], rbase_scale=[fixed], rtrim_scale=[trim])
        sheet["tests"] = {"replica": sheet["tests"]["replica"]}
        output = target / "datasheets/points" / f"{name}_fixed{round(100*fixed)}.yaml"
        output.write_text(header + yaml.safe_dump(sheet, sort_keys=False))
