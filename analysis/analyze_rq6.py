#!/usr/bin/env python3
"""
analyze_rq6.py
RQ6: CPU Overhead and NIC Offload Sensitivity
"""

import json
import os
import glob
import statistics

BASE = os.path.join(os.path.dirname(__file__), '..', 'results')

def throughput(pattern):
    vals = []
    for fp in glob.glob(pattern):
        try:
            with open(fp) as f:
                d = json.load(f)
            if 'error' not in d:
                vals.append(d['end']['sum_received']['bits_per_second'] / 1e9)
        except Exception:
            pass
    return statistics.mean(vals) if vals else None

def cpu_stats(pattern):
    idle_vals, soft_vals = [], []
    for fp in glob.glob(pattern):
        with open(fp) as f:
            for line in f:
                parts = line.split()
                if len(parts) < 12 or parts[1] != 'all':
                    continue
                try:
                    soft_vals.append(float(parts[7]))
                    idle_vals.append(float(parts[11]))
                except ValueError:
                    pass
    idle = statistics.mean(idle_vals) if idle_vals else None
    soft = statistics.mean(soft_vals) if soft_vals else None
    return idle, soft

def fmt(v, d=3):
    return f'{v:.{d}f}' if v is not None else 'N/A'

rows = [
    ('RQ1 Direto',   f'{BASE}/rq1/direto_*.json',      f'{BASE}/rq1/cpu_direto_*.txt'),
    ('RQ1 VXLAN',    f'{BASE}/rq1/vxlan_*.json',        f'{BASE}/rq1/cpu_vxlan_*.txt'),
    ('RQ6 Direto ON',f'{BASE}/rq6/direto_on_*.json',    f'{BASE}/rq6/cpu_direto_on_*.txt'),
    ('RQ6 VXLAN ON', f'{BASE}/rq6/vxlan_on_*.json',     f'{BASE}/rq6/cpu_vxlan_on_*.txt'),
    ('RQ6 Direto OFF',f'{BASE}/rq6/direto_off_*.json',  f'{BASE}/rq6/cpu_direto_off_*.txt'),
    ('RQ6 VXLAN OFF',f'{BASE}/rq6/vxlan_off_*.json',    f'{BASE}/rq6/cpu_vxlan_off_*.txt'),
]

print(f'{"Scenario":<16} {"Throughput":>12} {"%%idle":>7} {"%%soft":>7} {"CPU/Gbps":>10}')
print('-' * 56)

for label, json_pat, cpu_pat in rows:
    gbps   = throughput(json_pat)
    idle, soft = cpu_stats(cpu_pat)
    cpu_used   = (100 - idle) if idle is not None else None
    cpu_per_gb = cpu_used / gbps if cpu_used and gbps else None

    gbps_str = f'{gbps:.3f} Gbps' if gbps else 'FAILED'
    print(f'{label:<16} {gbps_str:>12} '
          f'{fmt(idle,1)+"%":>7} '
          f'{fmt(soft,3)+"%":>7} '
          f'{fmt(cpu_per_gb,3)+"%":>10}')