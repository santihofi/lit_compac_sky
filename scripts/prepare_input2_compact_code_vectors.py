#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Santiago Hofwimmer
# SPDX-License-Identifier: Apache-2.0 WITH SHL-2.1
"""Sweep the digital gain code inside ngspice at each of nine input combinations."""
import argparse
from pathlib import Path
import yaml

root = Path(__file__).resolve().parents[1]
source = root / "verification/porting/sky_input2_compact_ladder"
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--switch-copies", type=int, choices=[3, 4])
args = parser.parse_args()
target = source.parent / (f"sky_input2_compact_codes_sw{args.switch_copies}" if args.switch_copies else
                          "sky_input2_compact_code_vectors")
(target / "tb").mkdir(parents=True, exist_ok=True)
(target / "datasheets/pvt").mkdir(parents=True, exist_ok=True)
deck_source = source.parent / "sky_input2_compact_switches" if args.switch_copies else source
deck = (deck_source / "tb/replica.spice").read_text()
control = [".control", "save v(outp) v(outn) v(ibias) i(vdd)", "dc vgcode 0 31 1",
           "let gate=v(ibias)", "let current=-i(vdd)"]
for amp in [.1, .01]:
    for x, y in [(1, 1), (-1, 1), (-1, -1), (1, -1)]:
        control += [f"alter vd1 dc={x*amp}", f"alter vd2 dc={y*amp}",
                    "dc vgcode 0 31 1", "let diff=v(outp)-v(outn)"]
control += ["setplot dc1", "let k100=(dc2.diff-dc3.diff+dc4.diff-dc5.diff)/.04",
            "let k10=(dc6.diff-dc7.diff+dc8.diff-dc9.diff)/.0004", "let compr=k100/k10",
            "let points=length(k100)", "quit", ".endc"]
start, end = deck.index(".control"), deck.index(".endc") + len(".endc")
(target / "tb/codes.spice").write_text(deck[:start] + "\n".join(control) + deck[end:])
header = "# SPDX-FileCopyrightText: 2026 Santiago Hofwimmer\n# SPDX-License-Identifier: Apache-2.0 WITH SHL-2.1\n"
tests = {"codes": {"source": "netlist", "engine": "ngspice",
                                    "points": {"min": 32, "max": 32},
                                    "dc_signals": ["k100", "k10", "compr", "gate", "current"]}}
if args.switch_copies:
    for path in sorted((source / "datasheets/points").glob("*.yaml")):
        sheet = yaml.safe_load(path.read_text())
        sheet["parameters"].update(gcode=[0], switch_copies=[args.switch_copies])
        sheet["tests"] = tests
        (target / "datasheets/pvt" / path.name).write_text(header + yaml.safe_dump(sheet, sort_keys=False))
else:
    for corner in ["ff", "fs", "sf", "ss", "tt"]:
        sheet = yaml.safe_load(next((source / "datasheets/points").glob(f"{corner}_27C_1500mV_bias_0p9.yaml")).read_text())
        sheet["parameters"].update(gcode=[0], vdd=[1.45, 1.5, 1.65], temp=[0, 27, 80], bias_factor=[.9])
        sheet["tests"] = tests
        (target / f"datasheets/pvt/{corner}.yaml").write_text(header + yaml.safe_dump(sheet, sort_keys=False))
        if corner == "ff":
            sheet["parameters"].update(vdd=[1.5], temp=[27])
            (target / "datasheets/pilot.yaml").write_text(header + yaml.safe_dump(sheet, sort_keys=False))
(target / "settings.json").write_bytes((source / "settings.json").read_bytes())
