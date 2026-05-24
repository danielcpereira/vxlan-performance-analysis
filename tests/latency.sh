#!/bin/bash
ping -c 100 -i 0.2 192.168.0.100 > ~/results/latency/ping_direto.txt
ping -c 100 -i 0.2 10.0.0.1 > ~/results/latency/ping_vxlan.txt