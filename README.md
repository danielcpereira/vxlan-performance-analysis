# vxlan-performance-analysis
This repository contains the test scripts, raw results, and analysis code
for the paper "Virtual eXtensible LAN — Performance Analysis of VXLAN
Overlay Networks in a Single-Host Virtualized Environment", submitted for
the Edge and Cloud Virtualization course (DEI/FCTUC, 2025/2026).

The evaluation compares VXLAN overlay traffic against direct (non-encapsulated)
traffic across six research questions: 
- TCP baseline overhead,
- TCP vs UDP,
- Segment size impact,
- MTU and Jumbo Frames,
- Parallel stream scalability,
- CPU/NIC offload sensitivity.
