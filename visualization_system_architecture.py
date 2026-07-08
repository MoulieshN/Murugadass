#!/usr/bin/env python3
"""
Technical System Architecture Visualization
Detailed hardware and software components
"""

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle, Circle
import numpy as np

fig = plt.figure(figsize=(16, 12), dpi=300)
ax = fig.add_subplot(111)
ax.set_xlim(0, 100)
ax.set_ylim(0, 100)
ax.axis('off')

# Title
plt.text(50, 97, 'Technical System Architecture: Hardware & Software Components',
         ha='center', fontsize=16, fontweight='bold',
         bbox=dict(boxstyle='round,pad=0.7', facecolor='lightgray', alpha=0.5))

# ==================== LEFT: PATIENT-SIDE HARDWARE ====================
# Main container
patient_hw_box = FancyBboxPatch((2, 10), 28, 80, boxstyle="round,pad=0.5",
                                facecolor='#E3F2FD', alpha=0.3,
                                edgecolor='#1976D2', linewidth=3)
ax.add_patch(patient_hw_box)
plt.text(16, 88, 'PATIENT-SIDE HARDWARE', ha='center', fontsize=12, fontweight='bold', color='#1976D2')

# Layer 1: Motorized Platform
y_pos = 78
platform_box = FancyBboxPatch((4, y_pos), 24, 8, boxstyle="round,pad=0.3",
                              facecolor='#BBDEFB', edgecolor='#1565C0', linewidth=2)
ax.add_patch(platform_box)
plt.text(16, y_pos+6.5, '🔧 Motorized XYZ Platform', ha='center', fontsize=9, fontweight='bold')
plt.text(16, y_pos+4.5, 'X-axis: 150mm (Lateral)', ha='center', fontsize=7)
plt.text(16, y_pos+3, 'Y-axis: 100mm (Longitudinal)', ha='center', fontsize=7)
plt.text(16, y_pos+1.5, 'Z-axis: 150mm (Vertical)', ha='center', fontsize=7)

# Layer 2: Stepper Motors
y_pos = 68
motor_box = FancyBboxPatch((4, y_pos), 24, 8, boxstyle="round,pad=0.3",
                           facecolor='#FFE082', edgecolor='#F57C00', linewidth=2)
ax.add_patch(motor_box)
plt.text(16, y_pos+6.5, '⚙️ Stepper Motors (NEMA)', ha='center', fontsize=9, fontweight='bold')
plt.text(16, y_pos+4.5, 'Torque: 10 kg·cm', ha='center', fontsize=7)
plt.text(16, y_pos+3, 'Power: 12V, 2.3A', ha='center', fontsize=7)
plt.text(16, y_pos+1.5, 'Full-step + Micro-stepping modes', ha='center', fontsize=7)

# Layer 3: Motor Drivers
y_pos = 58
driver_box = FancyBboxPatch((4, y_pos), 24, 8, boxstyle="round,pad=0.3",
                            facecolor='#C5E1A5', edgecolor='#689F38', linewidth=2)
ax.add_patch(driver_box)
plt.text(16, y_pos+6.5, '📡 Motor Driver Modules (×3)', ha='center', fontsize=9, fontweight='bold')
plt.text(16, y_pos+4.5, 'PWM Signal Generation', ha='center', fontsize=7)
plt.text(16, y_pos+3, 'Direction Control', ha='center', fontsize=7)
plt.text(16, y_pos+1.5, 'Step Execution & Limit Switches', ha='center', fontsize=7)

# Layer 4: Raspberry Pi
y_pos = 47
rpi_box = FancyBboxPatch((4, y_pos), 24, 9, boxstyle="round,pad=0.3",
                         facecolor='#CE93D8', edgecolor='#7B1FA2', linewidth=2)
ax.add_patch(rpi_box)
plt.text(16, y_pos+7.5, '🖥️ Raspberry Pi 5 (8GB)', ha='center', fontsize=9, fontweight='bold')
plt.text(16, y_pos+5.5, 'CPU: Quad-core ARM Cortex-A76 @ 2.4GHz', ha='center', fontsize=6)
plt.text(16, y_pos+4, 'GPU: VideoCore VII @ 800MHz', ha='center', fontsize=6)
plt.text(16, y_pos+2.5, 'Dual 4Kp60 HDMI Output', ha='center', fontsize=6)
plt.text(16, y_pos+1, 'Integrated ISP for camera', ha='center', fontsize=6)

# Layer 5: Fundus Camera
y_pos = 36
fundus_box = FancyBboxPatch((4, y_pos), 24, 9, boxstyle="round,pad=0.3",
                            facecolor='#FFCCBC', edgecolor='#D84315', linewidth=2)
ax.add_patch(fundus_box)
plt.text(16, y_pos+7.5, '📷 Fundus Camera System', ha='center', fontsize=9, fontweight='bold')
plt.text(16, y_pos+5.5, 'High-resolution retinal imaging', ha='center', fontsize=7)
plt.text(16, y_pos+4, 'Camera activation control', ha='center', fontsize=7)
plt.text(16, y_pos+2.5, 'Image acquisition & recording', ha='center', fontsize=7)
plt.text(16, y_pos+1, 'Digital zoom capability', ha='center', fontsize=7)

# Layer 6: IP Camera
y_pos = 26
ip_camera_box = FancyBboxPatch((4, y_pos), 24, 8, boxstyle="round,pad=0.3",
                               facecolor='#F8BBD0', edgecolor='#C2185B', linewidth=2)
ax.add_patch(ip_camera_box)
plt.text(16, y_pos+6.5, '📹 IP Camera', ha='center', fontsize=9, fontweight='bold')
plt.text(16, y_pos+4.5, 'Environmental monitoring', ha='center', fontsize=7)
plt.text(16, y_pos+3, 'Wide-field patient view', ha='center', fontsize=7)
plt.text(16, y_pos+1.5, 'Platform motion monitoring', ha='center', fontsize=7)

# Layer 7: Power Supply
y_pos = 16
power_box = FancyBboxPatch((4, y_pos), 24, 8, boxstyle="round,pad=0.3",
                           facecolor='#B0BEC5', edgecolor='#37474F', linewidth=2)
ax.add_patch(power_box)
plt.text(16, y_pos+6.5, '⚡ Power Supply (SMPS)', ha='center', fontsize=9, fontweight='bold')
plt.text(16, y_pos+4.5, 'Input: 230V AC', ha='center', fontsize=7)
plt.text(16, y_pos+3, 'Output: 150W regulated', ha='center', fontsize=7)
plt.text(16, y_pos+1.5, 'Powers all subsystems', ha='center', fontsize=7)

# ==================== CENTER: CLOUD COMMUNICATION ====================
cloud_box = FancyBboxPatch((33, 20), 34, 60, boxstyle="round,pad=0.5",
                           facecolor='#FFF9C4', alpha=0.3,
                           edgecolor='#F9A825', linewidth=3, linestyle='--')
ax.add_patch(cloud_box)
plt.text(50, 78, '☁️ CLOUD INFRASTRUCTURE', ha='center', fontsize=12, fontweight='bold', color='#F57F17')

# Communication channels
channel_y_positions = [68, 56, 44]
channel_labels = [
    ('Channel 1: Motion Control', 'Joystick commands → Motor actuation', '#4CAF50'),
    ('Channel 2: Image/Video Data', 'Fundus images → Real-time streaming', '#2196F3'),
    ('Channel 3: Audio/Video', 'Bidirectional voice + monitoring', '#FF5722')
]

for i, (y_pos, (title, desc, color)) in enumerate(zip(channel_y_positions, channel_labels)):
    channel_box = FancyBboxPatch((35, y_pos), 30, 9, boxstyle="round,pad=0.3",
                                 facecolor=color, alpha=0.2, edgecolor=color, linewidth=2)
    ax.add_patch(channel_box)
    plt.text(50, y_pos+6.5, title, ha='center', fontsize=9, fontweight='bold', color=color)
    plt.text(50, y_pos+4, desc, ha='center', fontsize=7)
    plt.text(50, y_pos+2, 'Protocol: Internet TCP/IP', ha='center', fontsize=6, style='italic')

# gRPC Technology
grpc_box = FancyBboxPatch((38, 32), 24, 8, boxstyle="round,pad=0.3",
                          facecolor='#FFD54F', edgecolor='#F57C00', linewidth=2)
ax.add_patch(grpc_box)
plt.text(50, 38, '🚀 gRPC Framework', ha='center', fontsize=10, fontweight='bold')
plt.text(50, 36, 'High-performance RPC', ha='center', fontsize=7)
plt.text(50, 34.5, 'Low-latency streaming', ha='center', fontsize=7)
plt.text(50, 33, 'Efficient binary protocol', ha='center', fontsize=7)

# Tunneling mechanism
tunnel_box = FancyBboxPatch((38, 22), 24, 8, boxstyle="round,pad=0.3",
                            facecolor='#B39DDB', edgecolor='#5E35B1', linewidth=2)
ax.add_patch(tunnel_box)
plt.text(50, 28, '🔐 Tunneling Mechanism', ha='center', fontsize=10, fontweight='bold')
plt.text(50, 26, 'Persistent public endpoint', ha='center', fontsize=7)
plt.text(50, 24.5, 'Dynamic IP mapping', ha='center', fontsize=7)
plt.text(50, 23, 'Stable connectivity', ha='center', fontsize=7)

# ==================== RIGHT: DOCTOR-SIDE HARDWARE/SOFTWARE ====================
doctor_box = FancyBboxPatch((70, 10), 28, 80, boxstyle="round,pad=0.5",
                            facecolor='#E8F5E9', alpha=0.3,
                            edgecolor='#388E3C', linewidth=3)
ax.add_patch(doctor_box)
plt.text(84, 88, 'DOCTOR-SIDE SYSTEM', ha='center', fontsize=12, fontweight='bold', color='#388E3C')

# Layer 1: Computer Workstation
y_pos = 76
computer_box = FancyBboxPatch((72, y_pos), 24, 10, boxstyle="round,pad=0.3",
                              facecolor='#C8E6C9', edgecolor='#2E7D32', linewidth=2)
ax.add_patch(computer_box)
plt.text(84, y_pos+8, '💻 Computer Workstation', ha='center', fontsize=9, fontweight='bold')
plt.text(84, y_pos+6, 'Web browser interface', ha='center', fontsize=7)
plt.text(84, y_pos+4.5, 'Dual-view display:', ha='center', fontsize=7)
plt.text(84, y_pos+3, '• Primary: Fundus images', ha='center', fontsize=6)
plt.text(84, y_pos+1.5, '• Secondary: Patient monitoring', ha='center', fontsize=6)

# Layer 2: Joystick Controller
y_pos = 64
joystick_box = FancyBboxPatch((72, y_pos), 24, 10, boxstyle="round,pad=0.3",
                              facecolor='#FFE0B2', edgecolor='#E65100', linewidth=2)
ax.add_patch(joystick_box)
plt.text(84, y_pos+8, '🕹️ Joystick (Pretorian®)', ha='center', fontsize=9, fontweight='bold')
plt.text(84, y_pos+6, 'Industrial-grade electronic', ha='center', fontsize=7)
plt.text(84, y_pos+4.5, 'X-Y planar control', ha='center', fontsize=7)
plt.text(84, y_pos+3, 'Z-axis programmable buttons', ha='center', fontsize=7)
plt.text(84, y_pos+1.5, 'Continuous coordinate output', ha='center', fontsize=7)

# Layer 3: Front-End Software
y_pos = 51
frontend_box = FancyBboxPatch((72, y_pos), 24, 11, boxstyle="round,pad=0.3",
                              facecolor='#B2DFDB', edgecolor='#00695C', linewidth=2)
ax.add_patch(frontend_box)
plt.text(84, y_pos+9, '🌐 Front-End Software', ha='center', fontsize=9, fontweight='bold')
plt.text(84, y_pos+7, 'Technology: HTML + JavaScript', ha='center', fontsize=7)
plt.text(84, y_pos+5.5, 'Functions:', ha='center', fontsize=7, style='italic')
plt.text(84, y_pos+4, '• Joystick input acquisition', ha='center', fontsize=6)
plt.text(84, y_pos+2.5, '• Command transmission', ha='center', fontsize=6)
plt.text(84, y_pos+1, '• Video/image display', ha='center', fontsize=6)

# Layer 4: Back-End Software
y_pos = 38
backend_box = FancyBboxPatch((72, y_pos), 24, 11, boxstyle="round,pad=0.3",
                             facecolor='#D1C4E9', edgecolor='#512DA8', linewidth=2)
ax.add_patch(backend_box)
plt.text(84, y_pos+9, '⚙️ Back-End Software', ha='center', fontsize=9, fontweight='bold')
plt.text(84, y_pos+7, 'Python + Microdot Framework', ha='center', fontsize=7)
plt.text(84, y_pos+5.5, 'Functions:', ha='center', fontsize=7, style='italic')
plt.text(84, y_pos+4, '• Command processing', ha='center', fontsize=6)
plt.text(84, y_pos+2.5, '• GPIO motor control', ha='center', fontsize=6)
plt.text(84, y_pos+1, '• Device synchronization', ha='center', fontsize=6)

# Layer 5: Image Processing
y_pos = 26
opencv_box = FancyBboxPatch((72, y_pos), 24, 10, boxstyle="round,pad=0.3",
                            facecolor='#FFCCBC', edgecolor='#BF360C', linewidth=2)
ax.add_patch(opencv_box)
plt.text(84, y_pos+8, '📊 Image Processing', ha='center', fontsize=9, fontweight='bold')
plt.text(84, y_pos+6, 'OpenCV Library', ha='center', fontsize=7)
plt.text(84, y_pos+4.5, 'Image acquisition', ha='center', fontsize=7)
plt.text(84, y_pos+3, 'Video capture & streaming', ha='center', fontsize=7)
plt.text(84, y_pos+1.5, 'Real-time processing', ha='center', fontsize=7)

# Layer 6: Communication Protocol
y_pos = 15
protocol_box = FancyBboxPatch((72, y_pos), 24, 9, boxstyle="round,pad=0.3",
                              facecolor='#F0F4C3', edgecolor='#827717', linewidth=2)
ax.add_patch(protocol_box)
plt.text(84, y_pos+7, '🔗 Client-Server Architecture', ha='center', fontsize=9, fontweight='bold')
plt.text(84, y_pos+5, 'Web-based interface', ha='center', fontsize=7)
plt.text(84, y_pos+3.5, 'Real-time bidirectional comm.', ha='center', fontsize=7)
plt.text(84, y_pos+2, 'Seamless remote control', ha='center', fontsize=7)

# ==================== ARROWS SHOWING DATA FLOW ====================
# Patient to Cloud
arrow1 = FancyArrowPatch((30, 60), (33, 60),
                        arrowstyle='<->', mutation_scale=20, linewidth=3, color='#F57C00')
ax.add_patch(arrow1)

# Cloud to Doctor
arrow2 = FancyArrowPatch((67, 60), (70, 60),
                        arrowstyle='<->', mutation_scale=20, linewidth=3, color='#388E3C')
ax.add_patch(arrow2)

# Bottom info
info_box = FancyBboxPatch((2, 2), 96, 6, boxstyle="round,pad=0.3",
                          facecolor='#E0E0E0', edgecolor='black', linewidth=2)
ax.add_patch(info_box)
plt.text(50, 6.5, 'Key Features: Real-time remote operation • Low latency communication • Scalable architecture',
         ha='center', fontsize=9, fontweight='bold')
plt.text(50, 4.5, 'Suitable for primary health centers • Cost-effective • Extends specialist expertise to remote areas',
         ha='center', fontsize=8, style='italic')
plt.text(50, 2.5, 'Total Power: 150W | Communication: Internet-based | Control Latency: Minimal (gRPC)',
         ha='center', fontsize=7)

plt.tight_layout()
plt.savefig('/Users/cmouliesh/Downloads/system_architecture.png', dpi=300, bbox_inches='tight',
            facecolor='white', edgecolor='none')
print("✓ System architecture diagram saved: system_architecture.png")
plt.close()
