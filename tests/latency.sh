#!/bin/bash
ping -c 100 -i 0.2 192.168.0.100 > ~/testes/latencia/ping_direto.txt
ping -c 100 -i 0.2 10.0.0.1 > ~/testes/latencia/ping_vxlan.txt