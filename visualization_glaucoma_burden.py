#!/usr/bin/env python3
"""
Global Glaucoma Burden Visualization
Shows the problem statement with SDI-based analysis
"""

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle, Wedge
import matplotlib.patches as mpatches

fig = plt.figure(figsize=(16, 10), dpi=300)

# ==================== SUBPLOT 1: Glaucoma Cases by Development Level ====================
ax1 = plt.subplot(2, 3, 1)
categories = ['High-SDI\n(Developed)', 'Middle-SDI\n(Developing)', 'Low-SDI\n(Underdeveloped)']
cases_millions = [15, 45, 20.5]  # Approximate distribution
colors = ['#2E7D32', '#F57C00', '#C62828']

bars = ax1.bar(categories, cases_millions, color=colors, alpha=0.7, edgecolor='black', linewidth=2)
ax1.set_ylabel('Glaucoma Cases (Millions)', fontsize=11, fontweight='bold')
ax1.set_title('Global Glaucoma Distribution by SDI\n(2024)', fontsize=12, fontweight='bold')
ax1.set_ylim(0, 50)
ax1.grid(axis='y', alpha=0.3, linestyle='--')

for i, (bar, value) in enumerate(zip(bars, cases_millions)):
    height = bar.get_height()
    ax1.text(bar.get_x() + bar.get_width()/2., height + 1,
            f'{value}M', ha='center', va='bottom', fontsize=10, fontweight='bold')

# ==================== SUBPLOT 2: Undiagnosed Cases Percentage ====================
ax2 = plt.subplot(2, 3, 2)
categories = ['High-SDI', 'Middle-SDI', 'Low-SDI']
undiagnosed_pct = [45, 60, 80]  # Percentage undiagnosed
colors = ['#2E7D32', '#F57C00', '#C62828']

bars = ax2.bar(categories, undiagnosed_pct, color=colors, alpha=0.7, edgecolor='black', linewidth=2)
ax2.set_ylabel('Undiagnosed Cases (%)', fontsize=11, fontweight='bold')
ax2.set_title('Proportion of Undiagnosed Glaucoma\nby Development Level', fontsize=12, fontweight='bold')
ax2.set_ylim(0, 100)
ax2.grid(axis='y', alpha=0.3, linestyle='--')
ax2.axhline(y=50, color='red', linestyle='--', linewidth=2, alpha=0.5, label='50% threshold')

for bar, value in zip(bars, undiagnosed_pct):
    height = bar.get_height()
    ax2.text(bar.get_x() + bar.get_width()/2., height + 2,
            f'{value}%', ha='center', va='bottom', fontsize=10, fontweight='bold')

# ==================== SUBPLOT 3: Projected Growth to 2060 ====================
ax3 = plt.subplot(2, 3, 3)
years = [2024, 2030, 2040, 2050, 2060]
cases = [80.5, 100, 130, 160, 186.6]

ax3.plot(years, cases, marker='o', linewidth=3, markersize=10, color='#D32F2F', label='Projected cases')
ax3.fill_between(years, cases, alpha=0.3, color='#D32F2F')
ax3.set_xlabel('Year', fontsize=11, fontweight='bold')
ax3.set_ylabel('Global Cases (Millions)', fontsize=11, fontweight='bold')
ax3.set_title('Projected Global Glaucoma Burden\n(2024-2060)', fontsize=12, fontweight='bold')
ax3.grid(True, alpha=0.3, linestyle='--')
ax3.set_xlim(2020, 2065)

for year, case in zip(years, cases):
    ax3.annotate(f'{case}M', xy=(year, case), xytext=(0, 10),
                textcoords='offset points', ha='center', fontsize=9, fontweight='bold')

# ==================== SUBPLOT 4: Healthcare Access Challenges ====================
ax4 = plt.subplot(2, 3, 4)
challenges = ['Specialist\nShortage', 'Lack of\nInfrastructure', 'Geographic\nBarriers',
              'Economic\nConstraints', 'Low\nAwareness']
severity_low_sdi = [90, 85, 95, 90, 85]
severity_mid_sdi = [60, 50, 60, 55, 60]
severity_high_sdi = [30, 20, 25, 15, 35]

x = np.arange(len(challenges))
width = 0.25

bars1 = ax4.bar(x - width, severity_high_sdi, width, label='High-SDI', color='#2E7D32', alpha=0.7)
bars2 = ax4.bar(x, severity_mid_sdi, width, label='Middle-SDI', color='#F57C00', alpha=0.7)
bars3 = ax4.bar(x + width, severity_low_sdi, width, label='Low-SDI', color='#C62828', alpha=0.7)

ax4.set_ylabel('Severity Score (0-100)', fontsize=11, fontweight='bold')
ax4.set_title('Healthcare Access Challenges\nby Development Level', fontsize=12, fontweight='bold')
ax4.set_xticks(x)
ax4.set_xticklabels(challenges, fontsize=8)
ax4.legend(fontsize=9, loc='upper right')
ax4.grid(axis='y', alpha=0.3, linestyle='--')
ax4.set_ylim(0, 100)

# ==================== SUBPLOT 5: Population Coverage Analysis ====================
ax5 = plt.subplot(2, 3, 5)

# Create stacked bar chart showing diagnosed vs undiagnosed
categories = ['High-SDI', 'Middle-SDI', 'Low-SDI']
diagnosed = [55, 40, 20]
undiagnosed = [45, 60, 80]

x_pos = np.arange(len(categories))
width = 0.6

p1 = ax5.bar(x_pos, diagnosed, width, label='Diagnosed', color='#4CAF50', alpha=0.8)
p2 = ax5.bar(x_pos, undiagnosed, width, bottom=diagnosed, label='Undiagnosed', color='#F44336', alpha=0.8)

ax5.set_ylabel('Percentage (%)', fontsize=11, fontweight='bold')
ax5.set_title('Diagnostic Coverage vs Gap\n(Stacked View)', fontsize=12, fontweight='bold')
ax5.set_xticks(x_pos)
ax5.set_xticklabels(categories)
ax5.legend(loc='upper right', fontsize=10)
ax5.set_ylim(0, 100)

# Add percentage labels
for i, (d, u) in enumerate(zip(diagnosed, undiagnosed)):
    ax5.text(i, d/2, f'{d}%', ha='center', va='center', fontsize=10, fontweight='bold', color='white')
    ax5.text(i, d + u/2, f'{u}%', ha='center', va='center', fontsize=10, fontweight='bold', color='white')

# ==================== SUBPLOT 6: Solution Impact Potential ====================
ax6 = plt.subplot(2, 3, 6)

# Show potential impact of teleophthalmology
regions = ['High-SDI', 'Middle-SDI', 'Low-SDI']
current_detection = [55, 40, 20]
potential_with_tele = [75, 70, 60]

x = np.arange(len(regions))
width = 0.35

bars1 = ax6.bar(x - width/2, current_detection, width, label='Current Detection Rate',
                color='#FF6B6B', alpha=0.7, edgecolor='black')
bars2 = ax6.bar(x + width/2, potential_with_tele, width, label='With Teleophthalmology',
                color='#4ECDC4', alpha=0.7, edgecolor='black')

ax6.set_ylabel('Detection Rate (%)', fontsize=11, fontweight='bold')
ax6.set_title('Potential Impact of Teleophthalmology\nSolution', fontsize=12, fontweight='bold')
ax6.set_xticks(x)
ax6.set_xticklabels(regions)
ax6.legend(fontsize=9, loc='upper left')
ax6.set_ylim(0, 100)
ax6.grid(axis='y', alpha=0.3, linestyle='--')

# Add improvement arrows
for i, (curr, pot) in enumerate(zip(current_detection, potential_with_tele)):
    improvement = pot - curr
    ax6.annotate('', xy=(i, pot), xytext=(i, curr),
                arrowprops=dict(arrowstyle='->', lw=2, color='green'))
    ax6.text(i + 0.4, (curr + pot)/2, f'+{improvement}%',
            fontsize=9, fontweight='bold', color='green')

plt.suptitle('Global Glaucoma Burden & Teleophthalmology Solution Potential',
             fontsize=16, fontweight='bold', y=0.98)

plt.tight_layout()
plt.savefig('/Users/cmouliesh/Downloads/glaucoma_burden_analysis.png', dpi=300, bbox_inches='tight',
            facecolor='white', edgecolor='none')
print("✓ Glaucoma burden analysis saved: glaucoma_burden_analysis.png")
plt.close()
