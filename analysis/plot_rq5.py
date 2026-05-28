#!/usr/bin/env python3
"""
plot_rq5.py
RQ5: Parallel Stream Scalability - bar chart for IEEE paper
Grayscale version for print-friendly IEEE document
"""

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

# Data from analyze_results.py
streams = [1, 2, 4, 8]

direto_mean = [11.478, 7.191, 8.187, 11.677]
direto_std  = [0.369,  0.270, 3.568, 6.883]

vxlan_mean  = [7.982,  14.762, 14.925, 14.910]
vxlan_std   = [0.774,  0.420,  0.558,  0.142]

x = np.arange(len(streams))
width = 0.35

fig, ax = plt.subplots(figsize=(6, 3.5))

bars1 = ax.bar(x - width/2, direto_mean, width,
               yerr=direto_std, capsize=4,
               label='Direct', color='0.75', edgecolor='black',
               linewidth=0.8, error_kw=dict(ecolor='black', lw=1))

bars2 = ax.bar(x + width/2, vxlan_mean, width,
               yerr=vxlan_std, capsize=4,
               label='VXLAN', color='0.35', edgecolor='black',
               linewidth=0.8, error_kw=dict(ecolor='black', lw=1))

ax.set_xlabel('Number of parallel streams (P)')
ax.set_ylabel('Throughput (Gbps)')
ax.set_xticks(x)
ax.set_xticklabels([f'P={s}' for s in streams])
ax.set_ylim(0, 18)
ax.legend()
ax.yaxis.grid(True, linestyle='--', alpha=0.4, color='black')
ax.set_axisbelow(True)

plt.tight_layout()
plt.savefig('rq5_streams.pdf', bbox_inches='tight', dpi=300)
plt.savefig('rq5_streams.png', bbox_inches='tight', dpi=300)
print("Saved: rq5_streams.pdf and rq5_streams.png")