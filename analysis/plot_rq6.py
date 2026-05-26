#!/usr/bin/env python3
"""
plot_rq6.py
RQ6: CPU/Gbps per scenario — horizontal bar chart for IEEE paper
Grayscale version
"""

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

scenarios = [
    'VXLAN (OFF)',
    'Direct (OFF)',
    'VXLAN (ON)',
    'Direct (ON)',
    'RQ1 VXLAN',
    'RQ1 Direct',
]

cpu_per_gbps = [None, 4.273, 1.702, 1.497, 1.597, 1.290]
colors       = ['0.50', '0.75', '0.35', '0.75', '0.35', '0.75']
hatches      = ['', '', '///', '', '///', '']

fig, ax = plt.subplots(figsize=(6, 3.8))
y = np.arange(len(scenarios))

for i, (val, color, hatch) in enumerate(zip(cpu_per_gbps, colors, hatches)):
    if val is not None:
        ax.barh(y[i], val, color=color, edgecolor='black',
                linewidth=0.8, hatch=hatch, height=0.6)
    else:
        ax.barh(y[i], 0.3, color='white', edgecolor='black',
                linewidth=0.8, hatch='xxxxx', height=0.6)
        ax.text(0.35, y[i], 'failed', va='center',
                fontsize=9, style='italic')

ax.set_yticks(y)
ax.set_yticklabels(scenarios)
ax.set_xlabel('CPU cost per Gbps (%CPU/Gbps)')
ax.axvline(x=1.290, color='black', linestyle='--',
           linewidth=0.8, label='RQ1 Direct baseline')
ax.legend(fontsize=8, loc='lower right')
ax.xaxis.grid(True, linestyle='--', alpha=0.4, color='black')
ax.set_axisbelow(True)
ax.set_xlim(0, 5.5)

ax.axhline(y=1.5, color='black', linewidth=0.5, linestyle=':')
ax.axhline(y=3.5, color='black', linewidth=0.5, linestyle=':')

plt.tight_layout()
plt.savefig('rq6_cpu.pdf', bbox_inches='tight', dpi=300)
plt.savefig('rq6_cpu.png', bbox_inches='tight', dpi=300)
print("Saved: rq6_cpu.pdf and rq6_cpu.png")