#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Santiago Hofwimmer
# SPDX-License-Identifier: Apache-2.0 WITH SHL-2.1
"""Draw the experimental compact trim bank and verify its physical device netlist."""
import json
import os
import re
import subprocess
import tempfile
from pathlib import Path
import yaml
from jinja2 import Environment, StrictUndefined
from check_replica_schematic import circuits, compare

root = Path(__file__).resolve().parents[1]
base = root / "verification/porting"
source = base / "sky_input2_compact_ladder"
target = base / "sky_input2_compact_trim_schematic"
target.mkdir(exist_ok=True)
(target / "xschemrc").write_bytes((base / "sky_replica_schematic/schematic/xschemrc").read_bytes())
params = yaml.safe_load((source / "datasheets/points/ff_27C_1500mV_bias_0p9.yaml").read_text())["parameters"]
deck = Environment(undefined=StrictUndefined).from_string((source / "tb/replica.spice").read_text()).render(
    **{k: v[0] if isinstance(v, list) else 0 for k, v in params.items()})
body = re.search(r"^\.subckt gain_trim (.*?)\n(.*?)^\.ends", deck, re.S | re.M)
ports = body[1].split() + [f"gp{i}" for i in range(5)]
name = "compact_gain_trim"
devices = [line for line in re.sub(r"\n\+\s*", " ", body[2]).splitlines() if line.startswith("X")]
assert len(devices) == 37 and sum(line.startswith("Egp") for line in body[2].splitlines()) == 5
golden = ".subckt " + name + " " + " ".join(ports) + "\n" + "\n".join(devices) + "\n.ends"
header = "v {xschem version=3.4.8RC file_version=1.3}\nG {}\nK {}\nV {}\nS {}\nF {}\nE {}\n"
lines = [header, "T {Compact differential gain trim, six switch groups} 0 -190 0 0 0.6 0.6 {}"]
sym = [header.replace("K {}", 'K {type=subcircuit\nformat="@name @pinlist @symname"\nspectre_format="@name ( @pinlist ) @symname"\ntemplate="name=x1"}'),
       "L 4 0 0 220 0 {}", "L 4 0 0 0 300 {}", "L 4 220 0 220 300 {}", "L 4 0 300 220 300 {}",
       "T {@symname} 5 -35 0 0 0.25 0.25 {}", "T {@name} 5 -16 0 0 0.2 0.2 {}"]
for i, pin in enumerate(ports):
    direction = "in" if pin.startswith(("gt","gp")) else "inout"
    kind = "ipin" if direction == "in" else "iopin"
    lines.append(f"C {{devices/{kind}.sym}} {100 + (i%5)*360} {-120 + (i//5)*25} 0 0 {{name=p{i} lab={pin}}}")
    y = 12 + i*19
    sym += [f"L 4 -20 {y} 0 {y} {{}}", f"B 5 -22.5 {y-2.5} -17.5 {y+2.5} {{name={pin} dir={direction}}}",
            f"T {{{pin}}} 8 {y-6} 0 0 0.18 0.18 {{}}"]
for bit in range(5):
    lines.append(f"T {{Bit {bit}}} {100+(4-bit)*360} 30 0 0 0.4 0.4 {{}}")
for j, line in enumerate(devices):
    fields = line.split()
    ident = fields[0][1:]
    pos = next(i for i, t in enumerate(fields) if t.startswith("sky130_fd_pr__"))
    nodes = fields[1:pos]
    model = fields[pos].removeprefix("sky130_fd_pr__")
    props = dict(t.split("=", 1) for t in fields[pos+1:])
    assert float(props.pop("m")) == float(props["mult"])
    group = re.match(r"(RS|MSW)(\d)([PN]?)(\d*)", ident)
    if group:
        part, bit, side, stage = group.groups()
        x = 100 + (4-int(bit))*360
        y = 120 + (440 if side == "N" else 0)
        if part == "RS":
            y += 115 * int(stage or 0)
        else:
            y += 245
            x += 155 if ident.endswith("_P") else 0
    else:
        dummies = [r.split()[0][1:] for r in devices if not re.match(r"X(RS|MSW)", r)]
        k = dummies.index(ident)
        x, y = 100 + k%5*360, 1030 + k//5*160
    lib = Path(os.environ["PDKPATH"]) / "libs.tech/xschem/sky130_fd_pr" / (model + ".sym")
    pins = re.findall(r"^B 5 ([-\d.]+) ([-\d.]+) ([-\d.]+) ([-\d.]+) ", lib.read_text(), re.M)
    assert len(pins) == len(nodes)
    attr = " ".join(f"{k}={v}" for k, v in props.items())
    lines.append(f"C {{sky130_fd_pr/{model}.sym}} {x} {y} 0 0 {{name={ident} {attr} model={model} spiceprefix=X}}")
    for n, (net, coords) in enumerate(zip(nodes, pins)):
        a,b,c,d = map(float, coords)
        px, py = round(x+(a+c)/2), round(y+(b+d)/2)
        flip = int(px >= x)
        lines.append(f"C {{devices/lab_pin.sym}} {px} {py} 0 {flip} {{name=l{j}_{n} sig_type=std_logic lab={net}}}")
lines += ["T {Dummy devices} 0 935 0 0 0.4 0.4 {}", "T {Complementary controls gp0 to gp4 are driven by the testbench.} 0 -155 0 0 0.25 0.25 {}"]
(target / (name + ".sch")).write_text("\n".join(lines)+"\n")
(target / (name + ".sym")).write_text("\n".join(sym)+"\n")
with tempfile.TemporaryDirectory() as tmp:
    run = subprocess.run(["xschem","-n","-q","-x","-r","--rcfile",str(target/"xschemrc"),
                          "--tcl","set top_is_subckt 1","-o",tmp,str(target/(name+".sch"))],
                         cwd=target, text=True, capture_output=True)
    drawn = (Path(tmp)/(name+".spice")).read_text()
    if "IS MISSING" in drawn or "Error:" in run.stderr:
        raise ValueError(run.stderr + drawn[:500])
    result = compare(circuits(golden), circuits(drawn))
    assert result["cells"][name]["devices"] == len(devices)
    (target/"check.json").write_text(json.dumps(result, indent=2)+"\n")
    subckt = re.search(r"^\.subckt compact_gain_trim .*?^\.ends[^\n]*", drawn, re.S | re.M | re.I)[0]
    interface = [".subckt gain_trim " + body[1]]
    interface.extend(line for line in body[2].splitlines() if line.startswith("Egp"))
    interface += ["xtrim " + " ".join(ports) + " compact_gain_trim", ".ends", subckt]
    (target/"tb").mkdir(exist_ok=True)
    (target/"datasheets").mkdir(exist_ok=True)
    for path in (source/"tb").glob("*.spice"):
        updated, count = re.subn(r"^\.subckt gain_trim .*?^\.ends[^\n]*", lambda _: "\n".join(interface),
                                 path.read_text(), count=1, flags=re.M | re.S)
        assert count == 1
        (target/"tb"/path.name).write_text(updated)
    (target/"datasheets/replay.yaml").write_bytes((source/"datasheets/points/ff_27C_1500mV_bias_0p9.yaml").read_bytes())
    (target/"settings.json").write_bytes((source/"settings.json").read_bytes())
    print(result)
