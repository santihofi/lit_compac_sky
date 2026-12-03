#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Santiago Hofwimmer
# SPDX-License-Identifier: Apache-2.0 WITH SHL-2.1
"""Generate isolated resistor coupons and measure their serialized resistor markers."""
import json
import math
import os
import re
import subprocess
from pathlib import Path
import pya

assert os.environ["PDK"] == "sky130A"
root = Path(__file__).resolve().parents[1]
out = Path(os.environ["COUPON_DIR"])
out.mkdir(parents=True, exist_ok=True)
records = []
for name, family, original_l, scale, rc, rs, a in [
    ("fixed", "1p41", 13.035, .8, 254.77, 230.05, 46.08253447749805),
    ("trim", "2p85", .875, 1.7, 130.36, 113.56, 20.618422702078476),
    ("trim_dummy", "2p85", 10.76, 1.7, 130.36, 113.56, 20.618422702078476),
]:
    wanted = (68.05 + 56.46 * original_l) * 1.7 * scale
    raw_l = ((wanted - rc) + math.sqrt((wanted - rc)**2 - 4*rs*a)) / (2*rs)
    width = float(family.replace("p", "."))
    length = round(raw_l, 2)
    for mode, request_l in [("direct", length), ("corrected", round(length - .12, 2))]:
        ly = pya.Layout()
        ly.dbu = .005
        cell = ly.create_cell("res_poly", "skywater130", {"type": "sky130_fd_pr__res_high_po_" + family,
                                                         "len": request_l, "w": width, "gr": True})
        assert cell is not None
        top = ly.create_cell("coupon_" + name + "_" + mode)
        top.insert(pya.CellInstArray(cell.cell_index(), pya.Trans()))
        path = out / (top.name + ".gds")
        ly.write(str(path))
        read = pya.Layout()
        read.read(str(path))
        marker = pya.Region(read.top_cell().begin_shapes_rec(read.layer(66, 13)))
        assert marker.count() == 1, (name, marker.count())
        box = marker.bbox().to_dtype(read.dbu)
        assert abs(box.width() - width) < 1e-8 and abs(box.height() - (request_l + .12)) < 1e-8, (name, str(box))
        commands = f"""gds read {path.name}
    load {top.name}
    select top cell
    expand
    flatten probe_flat
    load probe_flat
    extract all
    ext2spice lvs
    ext2spice -o {top.name}.spice
    drc check
    drc catchup
    puts "COUPON_DRC [drc list count total]"
    quit -noprompt
    """
        rcfile = Path(os.environ["PDKPATH"]) / "libs.tech/magic/sky130A.magicrc"
        log = subprocess.run(["magic", "-dnull", "-noconsole", "-rcfile", str(rcfile)],
                             input=commands, cwd=out, text=True, capture_output=True, check=True)
        drc = int(re.search(r"COUPON_DRC (\d+)", log.stdout)[1])
        spice = (out / (top.name + ".spice")).read_text()
        devices = re.findall(r"^X\S+ .+ sky130_fd_pr__res_high_po_(\w+) l=([\d.]+)", spice, re.M)
        assert len(devices) == 1 and devices[0][0] == family, devices
        drawn = float(devices[0][1])
        assert abs(drawn - box.height()) < 1e-8
        model_r = rc + rs*drawn + a/drawn
        records.append(dict(name=name, mode=mode, family=family, continuous_length_um=raw_l,
                            requested_um=request_l, extracted_length_um=drawn, magic_drc_count=drc,
                            marker_length_um=box.height(), marker_width_um=box.width(), target_ohm=wanted,
                            extracted_length_model_ohm=model_r, error_percent=100*(model_r/wanted - 1),
                            guarded_bbox_um=str(read.top_cell().dbbox())))
(root / "doc/porting/evidence/input2_resistor_pcell_probe.json").write_text(json.dumps(records, indent=2) + "\n")
print(records)
