#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Santiago Hofwimmer
# SPDX-License-Identifier: Apache-2.0 WITH SHL-2.1
"""Measure low-code gain and shape versus bias for the three-group cold TT hole."""
from pathlib import Path
import yaml

root = Path(__file__).resolve().parents[1]
base = root / "verification/porting"
source = base / "sky_input2_compact_switches"
target = base / "sky_input2_compact_cold_bias"
(target/"tb").mkdir(parents=True, exist_ok=True)
(target/"datasheets").mkdir(exist_ok=True)
(target/"tb/replica.spice").write_bytes((source/"tb/replica.spice").read_bytes())
path = base/"sky_input2_compact_ladder/datasheets/points/tt_0C_1450mV_bias_0p85.yaml"
sheet = yaml.safe_load(path.read_text())
sheet["parameters"].update(gcode=[0,1,2], switch_copies=[3], bias_factor=[.55,.65,.75,.85,.95,1.05])
sheet["tests"] = {"replica":sheet["tests"]["replica"]}
header = "# SPDX-FileCopyrightText: 2026 Santiago Hofwimmer\n# SPDX-License-Identifier: Apache-2.0 WITH SHL-2.1\n"
(target/"datasheets/cold.yaml").write_text(header + yaml.safe_dump(sheet, sort_keys=False))
(target/"settings.json").write_bytes((source/"settings.json").read_bytes())
