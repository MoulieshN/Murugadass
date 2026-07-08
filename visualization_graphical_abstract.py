#!/usr/bin/env python3
"""
Graphical Abstract for Remote Ophthalmic Diagnostic Platform
This creates a comprehensive visual summary of the teleophthalmology system
"""

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle, Rectangle
import numpy as np

# Set up the figure with high DPI for publication quality
fig = plt.figure(figsize=(16, 10), dpi=300)
ax = fig.add_subplot(111)
ax.set_xlim(0, 100)
ax.set_ylim(0, 100)
ax.axis('off')

# Color scheme - professional scientific palette
color_primary = '#2E86AB'      # Blue - Healthcare/Trust
color_secondary = '#A23B72'    # Purple - Technology
color_accent = '#F18F01'       # Orange - Action/Connection
color_patient = '#C73E1D'      # Red - Patient side
color_doctor = '#06A77D'       # Green - Doctor side
color_cloud = '#4A5859'        # Gray - Cloud infrastructure

# Title
plt.text(50, 95, 'Remote Ophthalmic Diagnostic Platform',
         ha='center', va='top', fontsize=22, fontweight='bold',
         bbox=dict(boxstyle='round,pad=0.5', facecolor='lightgray', alpha=0.3))

# ==================== LEFT SIDE: PATIENT LOCATION ====================
# Patient Side Box
patient_box = FancyBboxPatch((5, 15), 35, 70,
                             boxstyle="round,pad=1",
                             facecolor=color_patient, alpha=0.1,
                             edgecolor=color_patient, linewidth=3)
ax.add_patch(patient_box)
plt.text(22.5, 82, 'Patient Location', ha='center', fontsize=14, fontweight='bold', color=color_patient)
plt.text(22.5, 78, '(Primary Healthcare Center)', ha='center', fontsize=10, style='italic')

# Patient Icon
patient_circle = Circle((22.5, 68), 3, facecolor='lightblue', edgecolor='navy', linewidth=2)
ax.add_patch(patient_circle)
plt.text(22.5, 68, '👤', ha='center', va='center', fontsize=24)
plt.text(22.5, 63, 'Patient', ha='center', fontsize=9, fontweight='bold')

# Motorized XYZ Platform
platform_box = FancyBboxPatch((12, 48), 21, 10,
                              boxstyle="round,pad=0.3",
                              facecolor='#E8F4F8', edgecolor=color_primary, linewidth=2)
ax.add_patch(platform_box)
plt.text(22.5, 55, 'Motorized XYZ', ha='center', fontsize=9, fontweight='bold')
plt.text(22.5, 52.5, 'Platform', ha='center', fontsize=9, fontweight='bold')
plt.text(22.5, 50, '(X: 150mm, Y: 100mm, Z: 150mm)', ha='center', fontsize=7)

# Stepper Motors
for i, (x_pos, label) in enumerate([(14, 'X'), (22.5, 'Y'), (31, 'Z')]):
    motor = Rectangle((x_pos-1.5, 45), 3, 2, facecolor='#FFD700', edgecolor='black', linewidth=1)
    ax.add_patch(motor)
    plt.text(x_pos, 46, label, ha='center', va='center', fontsize=8, fontweight='bold')

# Raspberry Pi Controller
rpi_box = FancyBboxPatch((12, 36), 21, 6,
                         boxstyle="round,pad=0.3",
                         facecolor='#90EE90', edgecolor='green', linewidth=2)
ax.add_patch(rpi_box)
plt.text(22.5, 40, 'Raspberry Pi 5', ha='center', fontsize=9, fontweight='bold')
plt.text(22.5, 37.5, 'Control Unit', ha='center', fontsize=8)

# Fundus Camera
camera_box = FancyBboxPatch((12, 27), 21, 6,
                            boxstyle="round,pad=0.3",
                            facecolor='#FFE4B5', edgecolor='#FF8C00', linewidth=2)
ax.add_patch(camera_box)
plt.text(22.5, 31, '📷 Fundus Camera', ha='center', fontsize=10, fontweight='bold')
plt.text(22.5, 28.5, 'Image Acquisition', ha='center', fontsize=8)

# IP Camera for monitoring
ip_camera = FancyBboxPatch((12, 19), 21, 5,
                           boxstyle="round,pad=0.3",
                           facecolor='#E6E6FA', edgecolor='purple', linewidth=2)
ax.add_patch(ip_camera)
plt.text(22.5, 22.5, '📹 IP Camera', ha='center', fontsize=9, fontweight='bold')
plt.text(22.5, 20.5, 'Environmental Monitoring', ha='center', fontsize=7)

# ==================== CENTER: CLOUD INFRASTRUCTURE ====================
# Cloud Box
cloud_box = FancyBboxPatch((43, 30), 14, 40,
                           boxstyle="round,pad=0.5",
                           facecolor=color_cloud, alpha=0.15,
                           edgecolor=color_cloud, linewidth=2, linestyle='--')
ax.add_patch(cloud_box)
plt.text(50, 68, '☁️', ha='center', fontsize=30)
plt.text(50, 64, 'Internet Cloud', ha='center', fontsize=11, fontweight='bold')
plt.text(50, 61, 'Communication', ha='center', fontsize=9)

# Communication Channels
channels = [
    ('Channel 1:\nMotion Control', 55),
    ('Channel 2:\nImage Data', 50),
    ('Channel 3:\nAudio/Video', 45),
]

for label, y_pos in channels:
    channel_box = FancyBboxPatch((44, y_pos-2), 12, 3.5,
                                 boxstyle="round,pad=0.2",
                                 facecolor='white', edgecolor=color_accent, linewidth=1.5)
    ax.add_patch(channel_box)
    plt.text(50, y_pos-0.25, label, ha='center', fontsize=7, va='center')

# gRPC Protocol
plt.text(50, 38, 'gRPC Protocol', ha='center', fontsize=8,
         bbox=dict(boxstyle='round,pad=0.3', facecolor='yellow', alpha=0.3))
plt.text(50, 35, 'Low-latency', ha='center', fontsize=7, style='italic')
plt.text(50, 33, 'Real-time Streaming', ha='center', fontsize=7, style='italic')

# ==================== RIGHT SIDE: OPHTHALMOLOGIST STATION ====================
# Doctor Side Box
doctor_box = FancyBboxPatch((60, 15), 35, 70,
                            boxstyle="round,pad=1",
                            facecolor=color_doctor, alpha=0.1,
                            edgecolor=color_doctor, linewidth=3)
ax.add_patch(doctor_box)
plt.text(77.5, 82, 'Ophthalmologist Station', ha='center', fontsize=14, fontweight='bold', color=color_doctor)
plt.text(77.5, 78, '(Remote Location)', ha='center', fontsize=10, style='italic')

# Ophthalmologist Icon
doctor_circle = Circle((77.5, 68), 3, facecolor='lightgreen', edgecolor='darkgreen', linewidth=2)
ax.add_patch(doctor_circle)
plt.text(77.5, 68, '👨‍⚕️', ha='center', va='center', fontsize=24)
plt.text(77.5, 63, 'Ophthalmologist', ha='center', fontsize=9, fontweight='bold')

# Computer Display - Dual View
display_box = FancyBboxPatch((65, 48), 25, 10,
                             boxstyle="round,pad=0.3",
                             facecolor='#F0F0F0', edgecolor='black', linewidth=2)
ax.add_patch(display_box)

# Primary View
view1 = Rectangle((66, 53), 11, 4, facecolor='#87CEEB', edgecolor='black', linewidth=1)
ax.add_patch(view1)
plt.text(71.5, 55, 'Primary View:', ha='center', fontsize=7, fontweight='bold')
plt.text(71.5, 55-1.5, 'Fundus Image', ha='center', fontsize=7)

# Secondary View
view2 = Rectangle((78, 53), 11, 4, facecolor='#FFB6C1', edgecolor='black', linewidth=1)
ax.add_patch(view2)
plt.text(83.5, 55, 'Secondary View:', ha='center', fontsize=7, fontweight='bold')
plt.text(83.5, 55-1.5, 'Patient Monitor', ha='center', fontsize=7)

plt.text(77.5, 49.5, '🖥️ Dual-View Display Interface', ha='center', fontsize=8)

# Joystick Control
joystick_box = FancyBboxPatch((68, 38), 19, 7,
                              boxstyle="round,pad=0.3",
                              facecolor='#DDA0DD', edgecolor='purple', linewidth=2)
ax.add_patch(joystick_box)
plt.text(77.5, 43, '🕹️ Joystick Controller', ha='center', fontsize=9, fontweight='bold')
plt.text(77.5, 41, '(Pretorian Industrial)', ha='center', fontsize=7)
plt.text(77.5, 39, 'X-Y Axes + Z-buttons', ha='center', fontsize=7)

# Software Interface
software_box = FancyBboxPatch((68, 28), 19, 7,
                              boxstyle="round,pad=0.3",
                              facecolor='#B0E0E6', edgecolor='blue', linewidth=2)
ax.add_patch(software_box)
plt.text(77.5, 33, '💻 Web Interface', ha='center', fontsize=9, fontweight='bold')
plt.text(77.5, 31, 'HTML/JavaScript', ha='center', fontsize=7)
plt.text(77.5, 29, 'Real-time Control', ha='center', fontsize=7)

# Audio System
audio_box = FancyBboxPatch((68, 20), 19, 5,
                           boxstyle="round,pad=0.3",
                           facecolor='#FFDAB9', edgecolor='orange', linewidth=2)
ax.add_patch(audio_box)
plt.text(77.5, 23, '🔊 Audio Communication', ha='center', fontsize=8, fontweight='bold')
plt.text(77.5, 21, 'Bidirectional Voice', ha='center', fontsize=7)

# ==================== ARROWS SHOWING DATA FLOW ====================
# Patient to Cloud - Control data upstream
arrow1 = FancyArrowPatch((40, 39), (43, 45),
                        arrowstyle='->', mutation_scale=25,
                        linewidth=2.5, color=color_accent, linestyle='--')
ax.add_patch(arrow1)

# Cloud to Doctor - Control data
arrow2 = FancyArrowPatch((57, 53), (60, 53),
                        arrowstyle='->', mutation_scale=25,
                        linewidth=2.5, color=color_accent)
ax.add_patch(arrow2)

# Doctor to Cloud - Commands
arrow3 = FancyArrowPatch((60, 45), (57, 45),
                        arrowstyle='<-', mutation_scale=25,
                        linewidth=2.5, color=color_primary)
ax.add_patch(arrow3)

# Cloud to Patient - Commands
arrow4 = FancyArrowPatch((43, 39), (40, 39),
                        arrowstyle='<-', mutation_scale=25,
                        linewidth=2.5, color=color_primary, linestyle='--')
ax.add_patch(arrow4)

# Image flow Patient to Cloud
arrow5 = FancyArrowPatch((40, 50), (43, 52),
                        arrowstyle='->', mutation_scale=25,
                        linewidth=3, color='red')
ax.add_patch(arrow5)

# Video flow Cloud to Doctor
arrow6 = FancyArrowPatch((57, 61), (60, 61),
                        arrowstyle='->', mutation_scale=25,
                        linewidth=3, color='red')
ax.add_patch(arrow6)

# ==================== BOTTOM: KEY FEATURES ====================
features_y = 10
feature_labels = [
    '✓ Remote Operation',
    '✓ Real-time Imaging',
    '✓ Low Latency',
    '✓ Cost-effective',
    '✓ Scalable Solution'
]

for i, label in enumerate(feature_labels):
    x_pos = 10 + i * 18
    plt.text(x_pos, features_y, label, ha='left', fontsize=8,
             bbox=dict(boxstyle='round,pad=0.4', facecolor='lightyellow',
                      edgecolor='orange', linewidth=1))

# ==================== TOP: PROBLEM STATEMENT ====================
problem_box = FancyBboxPatch((5, 88), 90, 5,
                             boxstyle="round,pad=0.3",
                             facecolor='#FFE6E6', edgecolor='red', linewidth=2)
ax.add_patch(problem_box)
plt.text(50, 91, 'Problem: 50-90% of glaucoma cases undiagnosed in resource-limited regions due to lack of specialists',
         ha='center', fontsize=9, style='italic')

# Solution highlight
solution_box = FancyBboxPatch((5, 3), 90, 4,
                              boxstyle="round,pad=0.3",
                              facecolor='#E6FFE6', edgecolor='green', linewidth=2)
ax.add_patch(solution_box)
plt.text(50, 5, 'Solution: Extends specialist expertise to remote areas without on-site deployment',
         ha='center', fontsize=10, fontweight='bold', color='darkgreen')

plt.tight_layout()
plt.savefig('/Users/cmouliesh/Downloads/graphical_abstract.png', dpi=300, bbox_inches='tight',
            facecolor='white', edgecolor='none')
print("✓ Graphical abstract saved: graphical_abstract.png")
plt.close()
