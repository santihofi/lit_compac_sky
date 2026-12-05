v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}

T {Compact differential gain trim, six switch groups} 0 -190 0 0 0.6 0.6 {}
C {devices/iopin.sym} 100 -120 0 0 {name=p0 lab=t4p}
C {devices/iopin.sym} 460 -120 0 0 {name=p1 lab=t4n}
C {devices/iopin.sym} 820 -120 0 0 {name=p2 lab=vcm}
C {devices/ipin.sym} 1180 -120 0 0 {name=p3 lab=gt0}
C {devices/ipin.sym} 1540 -120 0 0 {name=p4 lab=gt1}
C {devices/ipin.sym} 100 -95 0 0 {name=p5 lab=gt2}
C {devices/ipin.sym} 460 -95 0 0 {name=p6 lab=gt3}
C {devices/ipin.sym} 820 -95 0 0 {name=p7 lab=gt4}
C {devices/iopin.sym} 1180 -95 0 0 {name=p8 lab=ptap}
C {devices/iopin.sym} 1540 -95 0 0 {name=p9 lab=ntap}
C {devices/ipin.sym} 100 -70 0 0 {name=p10 lab=gp0}
C {devices/ipin.sym} 460 -70 0 0 {name=p11 lab=gp1}
C {devices/ipin.sym} 820 -70 0 0 {name=p12 lab=gp2}
C {devices/ipin.sym} 1180 -70 0 0 {name=p13 lab=gp3}
C {devices/ipin.sym} 1540 -70 0 0 {name=p14 lab=gp4}
T {Bit 0} 1540 30 0 0 0.4 0.4 {}
T {Bit 1} 1180 30 0 0 0.4 0.4 {}
T {Bit 2} 820 30 0 0 0.4 0.4 {}
T {Bit 3} 460 30 0 0 0.4 0.4 {}
T {Bit 4} 100 30 0 0 0.4 0.4 {}
C {sky130_fd_pr/res_high_po_2p85.sym} 100 120 0 0 {name=RS4P0 L=1.7365677756819353 mult=3 model=res_high_po_2p85 spiceprefix=X}
C {devices/lab_pin.sym} 100 150 0 1 {name=l0_0 sig_type=std_logic lab=mid4P1}
C {devices/lab_pin.sym} 100 90 0 1 {name=l0_1 sig_type=std_logic lab=t4p}
C {devices/lab_pin.sym} 80 120 0 0 {name=l0_2 sig_type=std_logic lab=ptap}
C {sky130_fd_pr/res_high_po_2p85.sym} 100 235 0 0 {name=RS4P1 L=1.7365677756819353 mult=3 model=res_high_po_2p85 spiceprefix=X}
C {devices/lab_pin.sym} 100 265 0 1 {name=l1_0 sig_type=std_logic lab=t3p}
C {devices/lab_pin.sym} 100 205 0 1 {name=l1_1 sig_type=std_logic lab=mid4P1}
C {devices/lab_pin.sym} 80 235 0 0 {name=l1_2 sig_type=std_logic lab=ptap}
C {sky130_fd_pr/res_high_po_2p85.sym} 460 120 0 0 {name=RS3P0 L=1.7365677756819353 mult=3 model=res_high_po_2p85 spiceprefix=X}
C {devices/lab_pin.sym} 460 150 0 1 {name=l2_0 sig_type=std_logic lab=t2p}
C {devices/lab_pin.sym} 460 90 0 1 {name=l2_1 sig_type=std_logic lab=t3p}
C {devices/lab_pin.sym} 440 120 0 0 {name=l2_2 sig_type=std_logic lab=ptap}
C {sky130_fd_pr/res_high_po_2p85.sym} 820 120 0 0 {name=RS2P0 L=1.7365677756819353 mult=6 model=res_high_po_2p85 spiceprefix=X}
C {devices/lab_pin.sym} 820 150 0 1 {name=l3_0 sig_type=std_logic lab=t1p}
C {devices/lab_pin.sym} 820 90 0 1 {name=l3_1 sig_type=std_logic lab=t2p}
C {devices/lab_pin.sym} 800 120 0 0 {name=l3_2 sig_type=std_logic lab=ptap}
C {sky130_fd_pr/res_high_po_2p85.sym} 1180 120 0 0 {name=RS1P0 L=1.7365677756819353 mult=12.0 model=res_high_po_2p85 spiceprefix=X}
C {devices/lab_pin.sym} 1180 150 0 1 {name=l4_0 sig_type=std_logic lab=t0p}
C {devices/lab_pin.sym} 1180 90 0 1 {name=l4_1 sig_type=std_logic lab=t1p}
C {devices/lab_pin.sym} 1160 120 0 0 {name=l4_2 sig_type=std_logic lab=ptap}
C {sky130_fd_pr/res_high_po_2p85.sym} 1540 120 0 0 {name=RS0P L=1.7365677756819353 mult=24.0 model=res_high_po_2p85 spiceprefix=X}
C {devices/lab_pin.sym} 1540 150 0 1 {name=l5_0 sig_type=std_logic lab=vcm}
C {devices/lab_pin.sym} 1540 90 0 1 {name=l5_1 sig_type=std_logic lab=t0p}
C {devices/lab_pin.sym} 1520 120 0 0 {name=l5_2 sig_type=std_logic lab=ptap}
C {sky130_fd_pr/nfet_01v8_lvt.sym} 100 365 0 0 {name=MSW4P L=0.35 W=7.365 nf=1 ad=2.13585 as=2.13585 pd=15.31 ps=15.31 nrd=0.039375424304141204 nrs=0.039375424304141204 sa=0 sb=0 sd=0 mult=6.0 model=nfet_01v8_lvt spiceprefix=X}
C {devices/lab_pin.sym} 120 335 0 1 {name=l6_0 sig_type=std_logic lab=t3p}
C {devices/lab_pin.sym} 80 365 0 0 {name=l6_1 sig_type=std_logic lab=gt4}
C {devices/lab_pin.sym} 120 395 0 1 {name=l6_2 sig_type=std_logic lab=t4p}
C {devices/lab_pin.sym} 120 365 0 1 {name=l6_3 sig_type=std_logic lab=ptap}
C {sky130_fd_pr/pfet_01v8_lvt.sym} 255 365 0 0 {name=MSW4P_P L=0.35 W=7.365 nf=1 ad=2.13585 as=2.13585 pd=15.31 ps=15.31 nrd=0.039375424304141204 nrs=0.039375424304141204 sa=0 sb=0 sd=0 mult=12 model=pfet_01v8_lvt spiceprefix=X}
C {devices/lab_pin.sym} 275 395 0 1 {name=l7_0 sig_type=std_logic lab=t3p}
C {devices/lab_pin.sym} 235 365 0 0 {name=l7_1 sig_type=std_logic lab=gp4}
C {devices/lab_pin.sym} 275 335 0 1 {name=l7_2 sig_type=std_logic lab=t4p}
C {devices/lab_pin.sym} 275 365 0 1 {name=l7_3 sig_type=std_logic lab=ntap}
C {sky130_fd_pr/nfet_01v8_lvt.sym} 460 365 0 0 {name=MSW3P L=0.35 W=14.73 nf=2 ad=2.13585 as=4.2717 pd=15.31 ps=30.62 nrd=0.019687712152070602 nrs=0.019687712152070602 sa=0 sb=0 sd=0 mult=6.0 model=nfet_01v8_lvt spiceprefix=X}
C {devices/lab_pin.sym} 480 335 0 1 {name=l8_0 sig_type=std_logic lab=t2p}
C {devices/lab_pin.sym} 440 365 0 0 {name=l8_1 sig_type=std_logic lab=gt3}
C {devices/lab_pin.sym} 480 395 0 1 {name=l8_2 sig_type=std_logic lab=t3p}
C {devices/lab_pin.sym} 480 365 0 1 {name=l8_3 sig_type=std_logic lab=ptap}
C {sky130_fd_pr/pfet_01v8_lvt.sym} 615 365 0 0 {name=MSW3P_P L=0.35 W=14.73 nf=2 ad=2.13585 as=4.2717 pd=15.31 ps=30.62 nrd=0.019687712152070602 nrs=0.019687712152070602 sa=0 sb=0 sd=0 mult=12 model=pfet_01v8_lvt spiceprefix=X}
C {devices/lab_pin.sym} 635 395 0 1 {name=l9_0 sig_type=std_logic lab=t2p}
C {devices/lab_pin.sym} 595 365 0 0 {name=l9_1 sig_type=std_logic lab=gp3}
C {devices/lab_pin.sym} 635 335 0 1 {name=l9_2 sig_type=std_logic lab=t3p}
C {devices/lab_pin.sym} 635 365 0 1 {name=l9_3 sig_type=std_logic lab=ntap}
C {sky130_fd_pr/nfet_01v8_lvt.sym} 820 365 0 0 {name=MSW2P L=0.35 W=29.46 nf=4 ad=4.2717 as=6.40755 pd=30.62 ps=45.93 nrd=0.009843856076035301 nrs=0.009843856076035301 sa=0 sb=0 sd=0 mult=6.0 model=nfet_01v8_lvt spiceprefix=X}
C {devices/lab_pin.sym} 840 335 0 1 {name=l10_0 sig_type=std_logic lab=t1p}
C {devices/lab_pin.sym} 800 365 0 0 {name=l10_1 sig_type=std_logic lab=gt2}
C {devices/lab_pin.sym} 840 395 0 1 {name=l10_2 sig_type=std_logic lab=t2p}
C {devices/lab_pin.sym} 840 365 0 1 {name=l10_3 sig_type=std_logic lab=ptap}
C {sky130_fd_pr/pfet_01v8_lvt.sym} 975 365 0 0 {name=MSW2P_P L=0.35 W=29.46 nf=4 ad=4.2717 as=6.40755 pd=30.62 ps=45.93 nrd=0.009843856076035301 nrs=0.009843856076035301 sa=0 sb=0 sd=0 mult=12 model=pfet_01v8_lvt spiceprefix=X}
C {devices/lab_pin.sym} 995 395 0 1 {name=l11_0 sig_type=std_logic lab=t1p}
C {devices/lab_pin.sym} 955 365 0 0 {name=l11_1 sig_type=std_logic lab=gp2}
C {devices/lab_pin.sym} 995 335 0 1 {name=l11_2 sig_type=std_logic lab=t2p}
C {devices/lab_pin.sym} 995 365 0 1 {name=l11_3 sig_type=std_logic lab=ntap}
C {sky130_fd_pr/nfet_01v8_lvt.sym} 1180 365 0 0 {name=MSW1P L=0.35 W=58.92 nf=8 ad=8.5434 as=10.67925 pd=61.24 ps=76.55 nrd=0.0049219280380176506 nrs=0.0049219280380176506 sa=0 sb=0 sd=0 mult=6.0 model=nfet_01v8_lvt spiceprefix=X}
C {devices/lab_pin.sym} 1200 335 0 1 {name=l12_0 sig_type=std_logic lab=t0p}
C {devices/lab_pin.sym} 1160 365 0 0 {name=l12_1 sig_type=std_logic lab=gt1}
C {devices/lab_pin.sym} 1200 395 0 1 {name=l12_2 sig_type=std_logic lab=t1p}
C {devices/lab_pin.sym} 1200 365 0 1 {name=l12_3 sig_type=std_logic lab=ptap}
C {sky130_fd_pr/pfet_01v8_lvt.sym} 1335 365 0 0 {name=MSW1P_P L=0.35 W=58.92 nf=8 ad=8.5434 as=10.67925 pd=61.24 ps=76.55 nrd=0.0049219280380176506 nrs=0.0049219280380176506 sa=0 sb=0 sd=0 mult=12 model=pfet_01v8_lvt spiceprefix=X}
C {devices/lab_pin.sym} 1355 395 0 1 {name=l13_0 sig_type=std_logic lab=t0p}
C {devices/lab_pin.sym} 1315 365 0 0 {name=l13_1 sig_type=std_logic lab=gp1}
C {devices/lab_pin.sym} 1355 335 0 1 {name=l13_2 sig_type=std_logic lab=t1p}
C {devices/lab_pin.sym} 1355 365 0 1 {name=l13_3 sig_type=std_logic lab=ntap}
C {sky130_fd_pr/res_high_po_2p85.sym} 100 560 0 0 {name=RS4N0 L=1.7365677756819353 mult=3 model=res_high_po_2p85 spiceprefix=X}
C {devices/lab_pin.sym} 100 590 0 1 {name=l14_0 sig_type=std_logic lab=mid4N1}
C {devices/lab_pin.sym} 100 530 0 1 {name=l14_1 sig_type=std_logic lab=t4n}
C {devices/lab_pin.sym} 80 560 0 0 {name=l14_2 sig_type=std_logic lab=ptap}
C {sky130_fd_pr/res_high_po_2p85.sym} 100 675 0 0 {name=RS4N1 L=1.7365677756819353 mult=3 model=res_high_po_2p85 spiceprefix=X}
C {devices/lab_pin.sym} 100 705 0 1 {name=l15_0 sig_type=std_logic lab=t3n}
C {devices/lab_pin.sym} 100 645 0 1 {name=l15_1 sig_type=std_logic lab=mid4N1}
C {devices/lab_pin.sym} 80 675 0 0 {name=l15_2 sig_type=std_logic lab=ptap}
C {sky130_fd_pr/res_high_po_2p85.sym} 460 560 0 0 {name=RS3N0 L=1.7365677756819353 mult=3 model=res_high_po_2p85 spiceprefix=X}
C {devices/lab_pin.sym} 460 590 0 1 {name=l16_0 sig_type=std_logic lab=t2n}
C {devices/lab_pin.sym} 460 530 0 1 {name=l16_1 sig_type=std_logic lab=t3n}
C {devices/lab_pin.sym} 440 560 0 0 {name=l16_2 sig_type=std_logic lab=ptap}
C {sky130_fd_pr/res_high_po_2p85.sym} 820 560 0 0 {name=RS2N0 L=1.7365677756819353 mult=6 model=res_high_po_2p85 spiceprefix=X}
C {devices/lab_pin.sym} 820 590 0 1 {name=l17_0 sig_type=std_logic lab=t1n}
C {devices/lab_pin.sym} 820 530 0 1 {name=l17_1 sig_type=std_logic lab=t2n}
C {devices/lab_pin.sym} 800 560 0 0 {name=l17_2 sig_type=std_logic lab=ptap}
C {sky130_fd_pr/res_high_po_2p85.sym} 1180 560 0 0 {name=RS1N0 L=1.7365677756819353 mult=12.0 model=res_high_po_2p85 spiceprefix=X}
C {devices/lab_pin.sym} 1180 590 0 1 {name=l18_0 sig_type=std_logic lab=t0n}
C {devices/lab_pin.sym} 1180 530 0 1 {name=l18_1 sig_type=std_logic lab=t1n}
C {devices/lab_pin.sym} 1160 560 0 0 {name=l18_2 sig_type=std_logic lab=ptap}
C {sky130_fd_pr/res_high_po_2p85.sym} 1540 560 0 0 {name=RS0N L=1.7365677756819353 mult=24.0 model=res_high_po_2p85 spiceprefix=X}
C {devices/lab_pin.sym} 1540 590 0 1 {name=l19_0 sig_type=std_logic lab=vcm}
C {devices/lab_pin.sym} 1540 530 0 1 {name=l19_1 sig_type=std_logic lab=t0n}
C {devices/lab_pin.sym} 1520 560 0 0 {name=l19_2 sig_type=std_logic lab=ptap}
C {sky130_fd_pr/nfet_01v8_lvt.sym} 100 805 0 0 {name=MSW4N L=0.35 W=7.365 nf=1 ad=2.13585 as=2.13585 pd=15.31 ps=15.31 nrd=0.039375424304141204 nrs=0.039375424304141204 sa=0 sb=0 sd=0 mult=6.0 model=nfet_01v8_lvt spiceprefix=X}
C {devices/lab_pin.sym} 120 775 0 1 {name=l20_0 sig_type=std_logic lab=t4n}
C {devices/lab_pin.sym} 80 805 0 0 {name=l20_1 sig_type=std_logic lab=gt4}
C {devices/lab_pin.sym} 120 835 0 1 {name=l20_2 sig_type=std_logic lab=t3n}
C {devices/lab_pin.sym} 120 805 0 1 {name=l20_3 sig_type=std_logic lab=ptap}
C {sky130_fd_pr/pfet_01v8_lvt.sym} 255 805 0 0 {name=MSW4N_P L=0.35 W=7.365 nf=1 ad=2.13585 as=2.13585 pd=15.31 ps=15.31 nrd=0.039375424304141204 nrs=0.039375424304141204 sa=0 sb=0 sd=0 mult=12 model=pfet_01v8_lvt spiceprefix=X}
C {devices/lab_pin.sym} 275 835 0 1 {name=l21_0 sig_type=std_logic lab=t4n}
C {devices/lab_pin.sym} 235 805 0 0 {name=l21_1 sig_type=std_logic lab=gp4}
C {devices/lab_pin.sym} 275 775 0 1 {name=l21_2 sig_type=std_logic lab=t3n}
C {devices/lab_pin.sym} 275 805 0 1 {name=l21_3 sig_type=std_logic lab=ntap}
C {sky130_fd_pr/nfet_01v8_lvt.sym} 460 805 0 0 {name=MSW3N L=0.35 W=14.73 nf=2 ad=2.13585 as=4.2717 pd=15.31 ps=30.62 nrd=0.019687712152070602 nrs=0.019687712152070602 sa=0 sb=0 sd=0 mult=6.0 model=nfet_01v8_lvt spiceprefix=X}
C {devices/lab_pin.sym} 480 775 0 1 {name=l22_0 sig_type=std_logic lab=t3n}
C {devices/lab_pin.sym} 440 805 0 0 {name=l22_1 sig_type=std_logic lab=gt3}
C {devices/lab_pin.sym} 480 835 0 1 {name=l22_2 sig_type=std_logic lab=t2n}
C {devices/lab_pin.sym} 480 805 0 1 {name=l22_3 sig_type=std_logic lab=ptap}
C {sky130_fd_pr/pfet_01v8_lvt.sym} 615 805 0 0 {name=MSW3N_P L=0.35 W=14.73 nf=2 ad=2.13585 as=4.2717 pd=15.31 ps=30.62 nrd=0.019687712152070602 nrs=0.019687712152070602 sa=0 sb=0 sd=0 mult=12 model=pfet_01v8_lvt spiceprefix=X}
C {devices/lab_pin.sym} 635 835 0 1 {name=l23_0 sig_type=std_logic lab=t3n}
C {devices/lab_pin.sym} 595 805 0 0 {name=l23_1 sig_type=std_logic lab=gp3}
C {devices/lab_pin.sym} 635 775 0 1 {name=l23_2 sig_type=std_logic lab=t2n}
C {devices/lab_pin.sym} 635 805 0 1 {name=l23_3 sig_type=std_logic lab=ntap}
C {sky130_fd_pr/nfet_01v8_lvt.sym} 820 805 0 0 {name=MSW2N L=0.35 W=29.46 nf=4 ad=4.2717 as=6.40755 pd=30.62 ps=45.93 nrd=0.009843856076035301 nrs=0.009843856076035301 sa=0 sb=0 sd=0 mult=6.0 model=nfet_01v8_lvt spiceprefix=X}
C {devices/lab_pin.sym} 840 775 0 1 {name=l24_0 sig_type=std_logic lab=t2n}
C {devices/lab_pin.sym} 800 805 0 0 {name=l24_1 sig_type=std_logic lab=gt2}
C {devices/lab_pin.sym} 840 835 0 1 {name=l24_2 sig_type=std_logic lab=t1n}
C {devices/lab_pin.sym} 840 805 0 1 {name=l24_3 sig_type=std_logic lab=ptap}
C {sky130_fd_pr/pfet_01v8_lvt.sym} 975 805 0 0 {name=MSW2N_P L=0.35 W=29.46 nf=4 ad=4.2717 as=6.40755 pd=30.62 ps=45.93 nrd=0.009843856076035301 nrs=0.009843856076035301 sa=0 sb=0 sd=0 mult=12 model=pfet_01v8_lvt spiceprefix=X}
C {devices/lab_pin.sym} 995 835 0 1 {name=l25_0 sig_type=std_logic lab=t2n}
C {devices/lab_pin.sym} 955 805 0 0 {name=l25_1 sig_type=std_logic lab=gp2}
C {devices/lab_pin.sym} 995 775 0 1 {name=l25_2 sig_type=std_logic lab=t1n}
C {devices/lab_pin.sym} 995 805 0 1 {name=l25_3 sig_type=std_logic lab=ntap}
C {sky130_fd_pr/nfet_01v8_lvt.sym} 1180 805 0 0 {name=MSW1N L=0.35 W=58.92 nf=8 ad=8.5434 as=10.67925 pd=61.24 ps=76.55 nrd=0.0049219280380176506 nrs=0.0049219280380176506 sa=0 sb=0 sd=0 mult=6.0 model=nfet_01v8_lvt spiceprefix=X}
C {devices/lab_pin.sym} 1200 775 0 1 {name=l26_0 sig_type=std_logic lab=t1n}
C {devices/lab_pin.sym} 1160 805 0 0 {name=l26_1 sig_type=std_logic lab=gt1}
C {devices/lab_pin.sym} 1200 835 0 1 {name=l26_2 sig_type=std_logic lab=t0n}
C {devices/lab_pin.sym} 1200 805 0 1 {name=l26_3 sig_type=std_logic lab=ptap}
C {sky130_fd_pr/pfet_01v8_lvt.sym} 1335 805 0 0 {name=MSW1N_P L=0.35 W=58.92 nf=8 ad=8.5434 as=10.67925 pd=61.24 ps=76.55 nrd=0.0049219280380176506 nrs=0.0049219280380176506 sa=0 sb=0 sd=0 mult=12 model=pfet_01v8_lvt spiceprefix=X}
C {devices/lab_pin.sym} 1355 835 0 1 {name=l27_0 sig_type=std_logic lab=t1n}
C {devices/lab_pin.sym} 1315 805 0 0 {name=l27_1 sig_type=std_logic lab=gp1}
C {devices/lab_pin.sym} 1355 775 0 1 {name=l27_2 sig_type=std_logic lab=t0n}
C {devices/lab_pin.sym} 1355 805 0 1 {name=l27_3 sig_type=std_logic lab=ntap}
C {sky130_fd_pr/nfet_01v8_lvt.sym} 1540 365 0 0 {name=MSW0 L=0.35 W=58.92 nf=8 ad=8.5434 as=10.67925 pd=61.24 ps=76.55 nrd=0.0049219280380176506 nrs=0.0049219280380176506 sa=0 sb=0 sd=0 mult=6.0 model=nfet_01v8_lvt spiceprefix=X}
C {devices/lab_pin.sym} 1560 335 0 1 {name=l28_0 sig_type=std_logic lab=t0p}
C {devices/lab_pin.sym} 1520 365 0 0 {name=l28_1 sig_type=std_logic lab=gt0}
C {devices/lab_pin.sym} 1560 395 0 1 {name=l28_2 sig_type=std_logic lab=t0n}
C {devices/lab_pin.sym} 1560 365 0 1 {name=l28_3 sig_type=std_logic lab=ptap}
C {sky130_fd_pr/pfet_01v8_lvt.sym} 1695 365 0 0 {name=MSW0_P L=0.35 W=58.92 nf=8 ad=8.5434 as=10.67925 pd=61.24 ps=76.55 nrd=0.0049219280380176506 nrs=0.0049219280380176506 sa=0 sb=0 sd=0 mult=12 model=pfet_01v8_lvt spiceprefix=X}
C {devices/lab_pin.sym} 1715 395 0 1 {name=l29_0 sig_type=std_logic lab=t0p}
C {devices/lab_pin.sym} 1675 365 0 0 {name=l29_1 sig_type=std_logic lab=gp0}
C {devices/lab_pin.sym} 1715 335 0 1 {name=l29_2 sig_type=std_logic lab=t0n}
C {devices/lab_pin.sym} 1715 365 0 1 {name=l29_3 sig_type=std_logic lab=ntap}
C {sky130_fd_pr/res_high_po_2p85.sym} 100 1030 0 0 {name=RDP L=1.7365677756819353 mult=36.0 model=res_high_po_2p85 spiceprefix=X}
C {devices/lab_pin.sym} 100 1060 0 1 {name=l30_0 sig_type=std_logic lab=ptap}
C {devices/lab_pin.sym} 100 1000 0 1 {name=l30_1 sig_type=std_logic lab=ptap}
C {devices/lab_pin.sym} 80 1030 0 0 {name=l30_2 sig_type=std_logic lab=ptap}
C {sky130_fd_pr/res_high_po_2p85.sym} 460 1030 0 0 {name=RDN L=1.7365677756819353 mult=36.0 model=res_high_po_2p85 spiceprefix=X}
C {devices/lab_pin.sym} 460 1060 0 1 {name=l31_0 sig_type=std_logic lab=ptap}
C {devices/lab_pin.sym} 460 1000 0 1 {name=l31_1 sig_type=std_logic lab=ptap}
C {devices/lab_pin.sym} 440 1030 0 0 {name=l31_2 sig_type=std_logic lab=ptap}
C {sky130_fd_pr/res_high_po_2p85.sym} 820 1030 0 0 {name=RDS L=16.033121298726574 mult=48.0 model=res_high_po_2p85 spiceprefix=X}
C {devices/lab_pin.sym} 820 1060 0 1 {name=l32_0 sig_type=std_logic lab=ptap}
C {devices/lab_pin.sym} 820 1000 0 1 {name=l32_1 sig_type=std_logic lab=ptap}
C {devices/lab_pin.sym} 800 1030 0 0 {name=l32_2 sig_type=std_logic lab=ptap}
C {sky130_fd_pr/nfet_01v8_lvt.sym} 1180 1030 0 0 {name=MDSP L=0.35 W=7.365 nf=1 ad=2.13585 as=2.13585 pd=15.31 ps=15.31 nrd=0.039375424304141204 nrs=0.039375424304141204 sa=0 sb=0 sd=0 mult=6.0 model=nfet_01v8_lvt spiceprefix=X}
C {devices/lab_pin.sym} 1200 1000 0 1 {name=l33_0 sig_type=std_logic lab=t4p}
C {devices/lab_pin.sym} 1160 1030 0 0 {name=l33_1 sig_type=std_logic lab=t4p}
C {devices/lab_pin.sym} 1200 1060 0 1 {name=l33_2 sig_type=std_logic lab=t4p}
C {devices/lab_pin.sym} 1200 1030 0 1 {name=l33_3 sig_type=std_logic lab=ptap}
C {sky130_fd_pr/pfet_01v8_lvt.sym} 1540 1030 0 0 {name=MDSP_P L=0.35 W=7.365 nf=1 ad=2.13585 as=2.13585 pd=15.31 ps=15.31 nrd=0.039375424304141204 nrs=0.039375424304141204 sa=0 sb=0 sd=0 mult=12 model=pfet_01v8_lvt spiceprefix=X}
C {devices/lab_pin.sym} 1560 1060 0 1 {name=l34_0 sig_type=std_logic lab=t4p}
C {devices/lab_pin.sym} 1520 1030 0 0 {name=l34_1 sig_type=std_logic lab=t4p}
C {devices/lab_pin.sym} 1560 1000 0 1 {name=l34_2 sig_type=std_logic lab=t4p}
C {devices/lab_pin.sym} 1560 1030 0 1 {name=l34_3 sig_type=std_logic lab=ntap}
C {sky130_fd_pr/nfet_01v8_lvt.sym} 100 1190 0 0 {name=MDSN L=0.35 W=7.365 nf=1 ad=2.13585 as=2.13585 pd=15.31 ps=15.31 nrd=0.039375424304141204 nrs=0.039375424304141204 sa=0 sb=0 sd=0 mult=6.0 model=nfet_01v8_lvt spiceprefix=X}
C {devices/lab_pin.sym} 120 1160 0 1 {name=l35_0 sig_type=std_logic lab=t4n}
C {devices/lab_pin.sym} 80 1190 0 0 {name=l35_1 sig_type=std_logic lab=t4n}
C {devices/lab_pin.sym} 120 1220 0 1 {name=l35_2 sig_type=std_logic lab=t4n}
C {devices/lab_pin.sym} 120 1190 0 1 {name=l35_3 sig_type=std_logic lab=ptap}
C {sky130_fd_pr/pfet_01v8_lvt.sym} 460 1190 0 0 {name=MDSN_P L=0.35 W=7.365 nf=1 ad=2.13585 as=2.13585 pd=15.31 ps=15.31 nrd=0.039375424304141204 nrs=0.039375424304141204 sa=0 sb=0 sd=0 mult=12 model=pfet_01v8_lvt spiceprefix=X}
C {devices/lab_pin.sym} 480 1220 0 1 {name=l36_0 sig_type=std_logic lab=t4n}
C {devices/lab_pin.sym} 440 1190 0 0 {name=l36_1 sig_type=std_logic lab=t4n}
C {devices/lab_pin.sym} 480 1160 0 1 {name=l36_2 sig_type=std_logic lab=t4n}
C {devices/lab_pin.sym} 480 1190 0 1 {name=l36_3 sig_type=std_logic lab=ntap}
T {Dummy devices} 0 935 0 0 0.4 0.4 {}
T {Complementary controls gp0 to gp4 are driven by the testbench.} 0 -155 0 0 0.25 0.25 {}
