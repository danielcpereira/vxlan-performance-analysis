#!/usr/bin/env python3
"""
analyze_results.py
VXLAN Performance Analysis — full results summary
"""

import json, os, glob, statistics

BASE = os.path.join(os.path.dirname(__file__), '..', 'results')

def throughput(pattern):
    vals = []
    for fp in glob.glob(pattern):
        try:
            with open(fp) as f:
                d = json.load(f)
            if 'error' not in d:
                vals.append(d['end']['sum_received']['bits_per_second']/1e9)
        except Exception:
            pass
    if not vals:
        return None, None
    return statistics.mean(vals), statistics.pstdev(vals)

def udp_stats(pattern):
    gbps, loss, jitter = [], [], []
    for fp in glob.glob(pattern):
        try:
            with open(fp) as f:
                d = json.load(f)
            if 'error' not in d:
                s = d['end']['sum']
                gbps.append(s['bits_per_second']/1e9)
                loss.append(s['lost_percent'])
                jitter.append(s['jitter_ms'])
        except Exception:
            pass
    m = lambda v: statistics.mean(v) if v else None
    return m(gbps), statistics.pstdev(gbps) if gbps else None, m(loss), m(jitter)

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

def overhead(d, v):
    return (d-v)/d*100 if d and v else None

def fmt(v, d=3, suffix=''):
    return f'{v:.{d}f}{suffix}' if v is not None else 'N/A'

SEP = '='*65

# RQ1
print(SEP)
print('RQ1: TCP Baseline — Direct vs VXLAN (MTU 1500/1450)')
print(SEP)
results_rq1 = {}
for modo in ['direto', 'vxlan']:
    m, s = throughput(f'{BASE}/rq1/{modo}_*.json')
    idle, soft = cpu_stats(f'{BASE}/rq1/cpu_{modo}_*.txt')
    cpu_per_gb = (100-idle)/m if idle and m else None
    results_rq1[modo] = m
    print(f'  {modo:8s}: {fmt(m)}±{fmt(s)} Gbps | '
          f'%idle={fmt(idle,1)} | %soft={fmt(soft,3)} | '
          f'CPU/Gbps={fmt(cpu_per_gb,3)}%')
print(f'  Overhead: {fmt(overhead(results_rq1["direto"], results_rq1["vxlan"]),1)}%')

# RQ2
print()
print(SEP)
print('RQ2: TCP vs UDP')
print(SEP)
for modo in ['direto', 'vxlan']:
    mg, sg, ml, mj = udp_stats(f'{BASE}/rq2/{modo}_udp_*.json')
    print(f'  {modo:8s} UDP: {fmt(mg)}±{fmt(sg)} Gbps | '
          f'loss={fmt(ml,2)}% | jitter={fmt(mj,3)} ms')
print(f'  TCP reference (RQ1): direto={fmt(results_rq1["direto"])} | '
      f'vxlan={fmt(results_rq1["vxlan"])} Gbps')

# RQ3
print()
print(SEP)
print('RQ3: TCP Segment Size (MSS) — GSO active')
print(SEP)
for mss in [256, 512, 1024, 1400]:
    md, sd = throughput(f'{BASE}/rq3/direto_mss{mss}_*.json')
    mv, sv = throughput(f'{BASE}/rq3/vxlan_mss{mss}_*.json')
    print(f'  MSS={mss:4d}B: '
          f'direto={fmt(md)}±{fmt(sd)} | '
          f'vxlan={fmt(mv)}±{fmt(sv)} | '
          f'overhead={fmt(overhead(md,mv),1)}%')

# RQ4
print()
print(SEP)
print('RQ4: MTU and Jumbo Frames')
print(SEP)
print(f'  Standard (1500/1450): '
      f'direto={fmt(results_rq1["direto"])} | '
      f'vxlan={fmt(results_rq1["vxlan"])} | '
      f'overhead={fmt(overhead(results_rq1["direto"],results_rq1["vxlan"]),1)}%')
for modo in ['direto', 'vxlan']:
    m, s = throughput(f'{BASE}/rq4/{modo}_jumbo_*.json')
    print(f'  Jumbo {modo:8s}: {fmt(m)}±{fmt(s)} Gbps')
mj_d, _ = throughput(f'{BASE}/rq4/direto_jumbo_*.json')
mj_v, _ = throughput(f'{BASE}/rq4/vxlan_jumbo_*.json')
print(f'  Jumbo overhead: {fmt(overhead(mj_d, mj_v),1)}%')

# RQ5
print()
print(SEP)
print('RQ5: Parallel Stream Scalability')
print(SEP)
for streams in [1, 2, 4, 8]:
    md, sd = throughput(f'{BASE}/rq5/direto_P{streams}_*.json')
    mv, sv = throughput(f'{BASE}/rq5/vxlan_P{streams}_*.json')
    print(f'  P={streams}: direto={fmt(md)}±{fmt(sd)} | '
          f'vxlan={fmt(mv)}±{fmt(sv)} | '
          f'overhead={fmt(overhead(md,mv),1)}%')

# RQ6
print()
print(SEP)
print('RQ6: CPU Overhead and NIC Offloads')
print(SEP)
rows = [
    ('RQ1 Direto',    f'{BASE}/rq1/direto_*.json',       f'{BASE}/rq1/cpu_direto_*.txt'),
    ('RQ1 VXLAN',     f'{BASE}/rq1/vxlan_*.json',         f'{BASE}/rq1/cpu_vxlan_*.txt'),
    ('RQ6 Direto ON', f'{BASE}/rq6/direto_on_*.json',     f'{BASE}/rq6/cpu_direto_on_*.txt'),
    ('RQ6 VXLAN ON',  f'{BASE}/rq6/vxlan_on_*.json',      f'{BASE}/rq6/cpu_vxlan_on_*.txt'),
    ('RQ6 Direto OFF',f'{BASE}/rq6/direto_off_*.json',    f'{BASE}/rq6/cpu_direto_off_*.txt'),
    ('RQ6 VXLAN OFF', f'{BASE}/rq6/vxlan_off_*.json',     f'{BASE}/rq6/cpu_vxlan_off_*.txt'),
]
print(f'  {"Scenario":<16} {"Throughput":>12} {"%idle":>7} {"%soft":>7} {"CPU/Gbps":>10}')
print('  ' + '-'*54)
for label, jp, cp in rows:
    m, _ = throughput(jp)
    idle, soft = cpu_stats(cp)
    cpu_per_gb = (100-idle)/m if idle and m else None
    gbps_str = f'{m:.3f} Gbps' if m else 'FAILED'
    print(f'  {label:<16} {gbps_str:>12} '
          f'{fmt(idle,1)+"%":>7} '
          f'{fmt(soft,3)+"%":>7} '
          f'{fmt(cpu_per_gb,3)+"%":>10}')

print()
print(SEP)
print('Latency (ping, 100 packets)')
print(SEP)
for modo, fp in [('Direct', f'{BASE}/latencia/ping_direto.txt'),
                 ('VXLAN',  f'{BASE}/latencia/ping_vxlan.txt')]:
    try:
        with open(fp) as f:
            last = [l for l in f if 'rtt' in l]
        print(f'  {modo}: {last[0].strip()}')
    except Exception:
        print(f'  {modo}: N/A')