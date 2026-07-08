#!/usr/bin/env python3
"""
Joystick Control Mechanism and Data Flow Visualization
"""

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle, Rectangle, Wedge
import numpy as np

fig = plt.figure(figsize=(16, 12), dpi=300)

# ==================== MAIN JOYSTICK COORDINATE SYSTEM ====================
ax1 = plt.subplot(2, 2, 1)
ax1.set_xlim(-1.5, 1.5)
ax1.set_ylim(-1.5, 1.5)
ax1.set_aspect('equal')
ax1.grid(True, alpha=0.3)
ax1.axhline(y=0, color='black', linewidth=2)
ax1.axvline(x=0, color='black', linewidth=2)
ax1.set_xlabel('X-axis (Left ← → Right)', fontsize=10, fontweight='bold')
ax1.set_ylabel('Y-axis (Back ← → Forward)', fontsize=10, fontweight='bold')
ax1.set_title('Joystick Coordinate System\n(2D Planar Control)', fontsize=12, fontweight='bold')

# Joystick base
base_circle = Circle((0, 0), 1.2, facecolor='lightgray', edgecolor='black', linewidth=2, alpha=0.3)
ax1.add_patch(base_circle)

# Neutral position
neutral = Circle((0, 0), 0.15, facecolor='green', edgecolor='darkgreen', linewidth=2)
ax1.add_patch(neutral)
ax1.text(0, -0.35, 'Neutral\n(0, 0)', ha='center', fontsize=8, fontweight='bold')

# Directional arrows and labels
directions = [
    (1, 0, 'Right\n(-X, 0)', 'right', '#FF6B6B'),
    (-1, 0, 'Left\n(+X, 0)', 'left', '#4ECDC4'),
    (0, 1, 'Forward\n(0, +Y)', 'top', '#95E1D3'),
    (0, -1, 'Backward\n(0, -Y)', 'bottom', '#F38181'),
]

for x, y, label, pos, color in directions:
    # Arrow
    arrow = FancyArrowPatch((0, 0), (x*0.9, y*0.9),
                           arrowstyle='->', mutation_scale=25,
                           linewidth=3, color=color, alpha=0.7)
    ax1.add_patch(arrow)

    # Position marker
    marker = Circle((x*0.9, y*0.9), 0.1, facecolor=color, edgecolor='black', linewidth=1.5)
    ax1.add_patch(marker)

    # Label
    if pos == 'right':
        ax1.text(x*1.1, y, label, ha='left', va='center', fontsize=8, fontweight='bold')
    elif pos == 'left':
        ax1.text(x*1.1, y, label, ha='right', va='center', fontsize=8, fontweight='bold')
    elif pos == 'top':
        ax1.text(x, y*1.15, label, ha='center', va='bottom', fontsize=8, fontweight='bold')
    else:
        ax1.text(x, y*1.15, label, ha='center', va='top', fontsize=8, fontweight='bold')

# Diagonal example
example_x, example_y = 0.6, 0.4
example_arrow = FancyArrowPatch((0, 0), (example_x, example_y),
                               arrowstyle='->', mutation_scale=20,
                               linewidth=2.5, color='purple', linestyle='--')
ax1.add_patch(example_arrow)
example_marker = Circle((example_x, example_y), 0.08, facecolor='purple', edgecolor='black')
ax1.add_patch(example_marker)
ax1.text(example_x+0.15, example_y+0.1, f'Example\n({example_x:.1f}, {example_y:.1f})',
         ha='left', fontsize=7, style='italic', color='purple')

# ==================== JOYSTICK DATA TABLE ====================
ax2 = plt.subplot(2, 2, 2)
ax2.axis('tight')
ax2.axis('off')
ax2.set_title('Joystick Output Data Table\n(Real-time Operation)', fontsize=12, fontweight='bold', pad=20)

# Create table data
table_data = [
    ['Joystick Position', 'X Output', 'Y Output', 'Z-Up Button', 'Z-Down Button', 'Platform Motion'],
    ['Neutral', '0', '0', '0', '0', 'No Motion'],
    ['Left', '+X (>0)', '0', '0', '0', 'Move Left'],
    ['Right', '-X (<0)', '0', '0', '0', 'Move Right'],
    ['Forward', '0', '+Y (>0)', '0', '0', 'Move Forward'],
    ['Backward', '0', '-Y (<0)', '0', '0', 'Move Backward'],
    ['Up Button', '0', '0', '1', '0', 'Move Up'],
    ['Down Button', '0', '0', '0', '1', 'Move Down'],
    ['Diagonal (e.g.)', '+0.6', '+0.4', '0', '0', 'Combined X+Y'],
]

# Color coding for rows
colors = [['#BDBDBD']*6]  # Header
colors += [['#E8F5E9']*6]  # Neutral
colors += [['#BBDEFB']*6] * 4  # Directional
colors += [['#FFE0B2']*6] * 2  # Z-buttons
colors += [['#E1BEE7']*6]  # Diagonal

table = ax2.table(cellText=table_data, cellLoc='center', loc='center',
                  cellColours=colors,
                  colWidths=[0.25, 0.15, 0.15, 0.15, 0.15, 0.2])
table.auto_set_font_size(False)
table.set_fontsize(8)
table.scale(1, 2.5)

# Make header bold
for i in range(6):
    cell = table[(0, i)]
    cell.set_text_props(weight='bold', fontsize=9)
    cell.set_facecolor('#616161')
    cell.set_text_props(color='white')

# ==================== AXIS FILTERING ALGORITHM ====================
ax3 = plt.subplot(2, 2, 3)
ax3.set_xlim(0, 10)
ax3.set_ylim(0, 10)
ax3.axis('off')
ax3.set_title('Axis-Filtering Algorithm\n(Prevents Unintended Motion)', fontsize=12, fontweight='bold')

# Flowchart
y_pos = 9

# Step 1
step1_box = FancyBboxPatch((1, y_pos-0.8), 8, 1, boxstyle="round,pad=0.1",
                           facecolor='#81C784', edgecolor='black', linewidth=2)
ax3.add_patch(step1_box)
ax3.text(5, y_pos-0.3, 'Read Joystick Data: (X, Y)', ha='center', fontsize=9, fontweight='bold')

arrow1 = FancyArrowPatch((5, y_pos-0.8), (5, y_pos-1.5),
                        arrowstyle='->', mutation_scale=15, linewidth=2, color='black')
ax3.add_patch(arrow1)

# Step 2
y_pos = 7
step2_box = FancyBboxPatch((1, y_pos-0.8), 8, 1, boxstyle="round,pad=0.1",
                           facecolor='#FFD54F', edgecolor='black', linewidth=2)
ax3.add_patch(step2_box)
ax3.text(5, y_pos-0.3, 'Determine Dominant Axis: |X| vs |Y|', ha='center', fontsize=9, fontweight='bold')

arrow2 = FancyArrowPatch((5, y_pos-0.8), (5, y_pos-1.5),
                        arrowstyle='->', mutation_scale=15, linewidth=2, color='black')
ax3.add_patch(arrow2)

# Decision Diamond
y_pos = 5
diamond_points = [(5, y_pos+0.7), (6.5, y_pos), (5, y_pos-0.7), (3.5, y_pos)]
diamond = mpatches.Polygon(diamond_points, facecolor='#FF8A65',
                          edgecolor='black', linewidth=2, alpha=0.8)
ax3.add_patch(diamond)
ax3.text(5, y_pos+0.2, '|X| > |Y|?', ha='center', fontsize=9, fontweight='bold')
ax3.text(5, y_pos-0.3, 'Decision', ha='center', fontsize=7, style='italic')

# Yes branch (X dominant)
arrow_yes_x = FancyArrowPatch((6.5, y_pos), (8.5, y_pos),
                             arrowstyle='->', mutation_scale=15, linewidth=2, color='green')
ax3.add_patch(arrow_yes_x)
ax3.text(7.5, y_pos+0.3, 'YES', ha='center', fontsize=8, color='green', fontweight='bold')

yes_box = FancyBboxPatch((7, y_pos+0.8), 2.5, 1.2, boxstyle="round,pad=0.1",
                         facecolor='#A5D6A7', edgecolor='green', linewidth=2)
ax3.add_patch(yes_box)
ax3.text(8.25, y_pos+1.8, 'X-Axis', ha='center', fontsize=8, fontweight='bold')
ax3.text(8.25, y_pos+1.4, 'Control', ha='center', fontsize=8, fontweight='bold')
ax3.text(8.25, y_pos+0.9, 'Set Y=0', ha='center', fontsize=7, style='italic')

# No branch (Y dominant)
arrow_no_y = FancyArrowPatch((3.5, y_pos), (1.5, y_pos),
                            arrowstyle='->', mutation_scale=15, linewidth=2, color='red')
ax3.add_patch(arrow_no_y)
ax3.text(2.5, y_pos+0.3, 'NO', ha='center', fontsize=8, color='red', fontweight='bold')

no_box = FancyBboxPatch((0.25, y_pos+0.8), 2.5, 1.2, boxstyle="round,pad=0.1",
                        facecolor='#EF9A9A', edgecolor='red', linewidth=2)
ax3.add_patch(no_box)
ax3.text(1.5, y_pos+1.8, 'Y-Axis', ha='center', fontsize=8, fontweight='bold')
ax3.text(1.5, y_pos+1.4, 'Control', ha='center', fontsize=8, fontweight='bold')
ax3.text(1.5, y_pos+0.9, 'Set X=0', ha='center', fontsize=7, style='italic')

# Converge arrows
arrow_conv1 = FancyArrowPatch((8.25, y_pos+0.8), (5, y_pos-1.3),
                             arrowstyle='->', mutation_scale=15, linewidth=2, color='black')
ax3.add_patch(arrow_conv1)
arrow_conv2 = FancyArrowPatch((1.5, y_pos+0.8), (5, y_pos-1.3),
                             arrowstyle='->', mutation_scale=15, linewidth=2, color='black')
ax3.add_patch(arrow_conv2)

# Final step
y_pos = 2.5
final_box = FancyBboxPatch((1, y_pos-0.8), 8, 1, boxstyle="round,pad=0.1",
                           facecolor='#90CAF9', edgecolor='black', linewidth=2)
ax3.add_patch(final_box)
ax3.text(5, y_pos-0.3, 'Send Filtered Command to Motors', ha='center', fontsize=9, fontweight='bold')

arrow_final = FancyArrowPatch((5, y_pos-0.8), (5, y_pos-1.3),
                             arrowstyle='->', mutation_scale=15, linewidth=2, color='black')
ax3.add_patch(arrow_final)

# Output
y_pos = 1
output_box = FancyBboxPatch((1, y_pos-0.8), 8, 1, boxstyle="round,pad=0.1",
                            facecolor='#CE93D8', edgecolor='black', linewidth=2)
ax3.add_patch(output_box)
ax3.text(5, y_pos-0.3, 'Platform Moves in Single Axis Only', ha='center', fontsize=9, fontweight='bold')

# ==================== Z-AXIS CONTROL ====================
ax4 = plt.subplot(2, 2, 4)
ax4.set_xlim(0, 10)
ax4.set_ylim(0, 10)
ax4.axis('off')
ax4.set_title('Z-Axis Control Mechanism\n(Button-Based)', fontsize=12, fontweight='bold')

# Z-axis buttons visualization
y_pos = 8
button_up_box = FancyBboxPatch((1, y_pos-0.5), 3.5, 1.5, boxstyle="round,pad=0.2",
                               facecolor='#A5D6A7', edgecolor='green', linewidth=3)
ax4.add_patch(button_up_box)
ax4.text(2.75, y_pos+0.5, '🔼 UP Button', ha='center', fontsize=10, fontweight='bold')
ax4.text(2.75, y_pos-0.2, 'Value: 1 (Active)', ha='center', fontsize=8)

button_down_box = FancyBboxPatch((5.5, y_pos-0.5), 3.5, 1.5, boxstyle="round,pad=0.2",
                                 facecolor='#EF9A9A', edgecolor='red', linewidth=3)
ax4.add_patch(button_down_box)
ax4.text(7.25, y_pos+0.5, '🔽 DOWN Button', ha='center', fontsize=10, fontweight='bold')
ax4.text(7.25, y_pos-0.2, 'Value: 1 (Active)', ha='center', fontsize=8)

# Arrows down
arrow_up = FancyArrowPatch((2.75, y_pos-0.5), (2.75, y_pos-2),
                          arrowstyle='->', mutation_scale=20, linewidth=2.5, color='green')
ax4.add_patch(arrow_up)

arrow_down = FancyArrowPatch((7.25, y_pos-0.5), (7.25, y_pos-2),
                            arrowstyle='->', mutation_scale=20, linewidth=2.5, color='red')
ax4.add_patch(arrow_down)

# Platform response
y_pos = 5
platform_up = FancyBboxPatch((1, y_pos-0.5), 3.5, 1.5, boxstyle="round,pad=0.2",
                             facecolor='#C5E1A5', edgecolor='darkgreen', linewidth=2)
ax4.add_patch(platform_up)
ax4.text(2.75, y_pos+0.5, 'Platform Moves', ha='center', fontsize=9, fontweight='bold')
ax4.text(2.75, y_pos-0.2, 'UPWARD (+Z)', ha='center', fontsize=9, color='darkgreen')

platform_down = FancyBboxPatch((5.5, y_pos-0.5), 3.5, 1.5, boxstyle="round,pad=0.2",
                               facecolor='#FFCCBC', edgecolor='darkred', linewidth=2)
ax4.add_patch(platform_down)
ax4.text(7.25, y_pos+0.5, 'Platform Moves', ha='center', fontsize=9, fontweight='bold')
ax4.text(7.25, y_pos-0.2, 'DOWNWARD (-Z)', ha='center', fontsize=9, color='darkred')

# Binary control explanation
y_pos = 3
binary_box = FancyBboxPatch((1.5, y_pos-1), 7, 2, boxstyle="round,pad=0.3",
                            facecolor='#FFF9C4', edgecolor='orange', linewidth=2)
ax4.add_patch(binary_box)
ax4.text(5, y_pos+0.5, 'Binary Control Scheme', ha='center', fontsize=11, fontweight='bold')
ax4.text(5, y_pos-0.1, '1 = Button Pressed → Motor Active', ha='center', fontsize=8)
ax4.text(5, y_pos-0.6, '0 = Button Released → Motor Inactive', ha='center', fontsize=8)

# Motion range indicator
y_pos = 0.5
range_box = FancyBboxPatch((1.5, y_pos-0.5), 7, 1, boxstyle="round,pad=0.2",
                           facecolor='#E1BEE7', edgecolor='purple', linewidth=2)
ax4.add_patch(range_box)
ax4.text(5, y_pos+0.1, 'Z-Axis Range: 150mm (Chin to Forehead)', ha='center',
         fontsize=9, fontweight='bold', color='purple')

plt.suptitle('Joystick Control System: Coordinate Mapping & Filtering Algorithm',
             fontsize=14, fontweight='bold', y=0.98)

plt.tight_layout()
plt.savefig('/Users/cmouliesh/Downloads/joystick_control_mechanism.png', dpi=300, bbox_inches='tight',
            facecolor='white', edgecolor='none')
print("✓ Joystick control mechanism saved: joystick_control_mechanism.png")
plt.close()
