#!/usr/bin/env python3
"""
plot_rq3.py
RQ3: Encapsulation overhead vs requested MSS — line chart for IEEE paper
Grayscale version
"""

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

mss    = [256, 512, 1024, 1400]

direto = [11.512, 11.651, 11.817, 11.322]
vxlan  = [9.304,  8.886,  9.420,  8.090]

direto_std = [0.417, 0.309, 0.272, 0.441]
vxlan_std  = [0.347, 0.831, 0.446, 0.704]

overhead = [(d-v)/d*100 for d, v in zip(direto, vxlan)]

fig, ax1 = plt.subplots(figsize=(6, 3.5))

ax1.errorbar(mss, direto, yerr=direto_std, fmt='-o',
             color='0.60', linewidth=1.5, capsize=4,
             markersize=5, label='Direct')
ax1.errorbar(mss, vxlan, yerr=vxlan_std, fmt='--s',
             color='0.20', linewidth=1.5, capsize=4,
             markersize=5, label='VXLAN')

ax1.set_xlabel('Requested MSS (bytes)')
ax1.set_ylabel('Throughput (Gbps)')
ax1.set_ylim(6, 14)
ax1.set_xticks(mss)
ax1.yaxis.grid(True, linestyle='--', alpha=0.4, color='black')
ax1.set_axisbelow(True)

ax2 = ax1.twinx()
ax2.plot(mss, overhead, ':^', color='0.10', linewidth=1.2,
         markersize=5, label='Overhead (%)')
ax2.set_ylabel('Encapsulation overhead (%)')
ax2.set_ylim(10, 40)

lines1, labels1 = ax1.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax1.legend(lines1 + lines2, labels1 + labels2,
           fontsize=8, loc='lower left')

plt.tight_layout()
plt.savefig('rq3_mss.pdf', bbox_inches='tight', dpi=300)
plt.savefig('rq3_mss.png', bbox_inches='tight', dpi=300)
print("Saved: rq3_mss.pdf and rq3_mss.png")