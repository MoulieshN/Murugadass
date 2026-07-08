#!/usr/bin/env python3
"""
Comprehensive Workflow Diagram for Teleophthalmology System
Shows the complete operational flow from patient arrival to diagnosis
"""

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle
import numpy as np

fig = plt.figure(figsize=(14, 18), dpi=300)
ax = fig.add_subplot(111)
ax.set_xlim(0, 100)
ax.set_ylim(0, 120)
ax.axis('off')

# Color palette
c_start = '#4ECDC4'
c_patient = '#FF6B6B'
c_tech = '#4A90E2'
c_doctor = '#50C878'
c_decision = '#FFD93D'
c_cloud = '#95A5A6'

# Title
plt.text(50, 117, 'Teleophthalmology Workflow: Complete Diagnostic Process',
         ha='center', fontsize=18, fontweight='bold',
         bbox=dict(boxstyle='round,pad=0.8', facecolor='lightgray', alpha=0.5))

# ==================== PHASE 1: PATIENT ARRIVAL ====================
y_pos = 110

# Step 1: Patient Arrival
box1 = FancyBboxPatch((35, y_pos), 30, 5, boxstyle="round,pad=0.5",
                      facecolor=c_start, alpha=0.7, edgecolor='black', linewidth=2)
ax.add_patch(box1)
plt.text(50, y_pos+2.5, 'Step 1: Patient Arrives at PHC', ha='center', fontsize=10, fontweight='bold')

# Arrow down
arrow = FancyArrowPatch((50, y_pos), (50, y_pos-4),
                       arrowstyle='->', mutation_scale=20, linewidth=2, color='black')
ax.add_patch(arrow)

# ==================== PHASE 2: REGISTRATION ====================
y_pos = 101

box2 = FancyBboxPatch((35, y_pos), 30, 5, boxstyle="round,pad=0.5",
                      facecolor=c_patient, alpha=0.6, edgecolor='black', linewidth=2)
ax.add_patch(box2)
plt.text(50, y_pos+3.5, 'Step 2: Registration & Initial Assessment',
         ha='center', fontsize=10, fontweight='bold')
plt.text(50, y_pos+1.5, 'by Local Healthcare Worker', ha='center', fontsize=8, style='italic')

arrow = FancyArrowPatch((50, y_pos), (50, y_pos-4),
                       arrowstyle='->', mutation_scale=20, linewidth=2, color='black')
ax.add_patch(arrow)

# ==================== PHASE 3: PATIENT POSITIONING ====================
y_pos = 92

box3 = FancyBboxPatch((35, y_pos), 30, 5, boxstyle="round,pad=0.5",
                      facecolor=c_patient, alpha=0.6, edgecolor='black', linewidth=2)
ax.add_patch(box3)
plt.text(50, y_pos+3.5, 'Step 3: Patient Positioning',
         ha='center', fontsize=10, fontweight='bold')
plt.text(50, y_pos+1.5, 'Patient seated at chin-rest assembly', ha='center', fontsize=8, style='italic')

arrow = FancyArrowPatch((50, y_pos), (50, y_pos-4),
                       arrowstyle='->', mutation_scale=20, linewidth=2, color='black')
ax.add_patch(arrow)

# ==================== PHASE 4: SYSTEM INITIALIZATION ====================
y_pos = 83

box4 = FancyBboxPatch((35, y_pos), 30, 5, boxstyle="round,pad=0.5",
                      facecolor=c_tech, alpha=0.6, edgecolor='black', linewidth=2)
ax.add_patch(box4)
plt.text(50, y_pos+3.5, 'Step 4: System Initialization',
         ha='center', fontsize=10, fontweight='bold')
plt.text(50, y_pos+1.5, 'Power on motorized platform & cameras', ha='center', fontsize=8, style='italic')

arrow = FancyArrowPatch((50, y_pos), (50, y_pos-4),
                       arrowstyle='->', mutation_scale=20, linewidth=2, color='black')
ax.add_patch(arrow)

# ==================== PHASE 5: CLOUD CONNECTION ====================
y_pos = 74

box5 = FancyBboxPatch((35, y_pos), 30, 5, boxstyle="round,pad=0.5",
                      facecolor=c_cloud, alpha=0.6, edgecolor='black', linewidth=2)
ax.add_patch(box5)
plt.text(50, y_pos+3.5, 'Step 5: Establish Cloud Connection',
         ha='center', fontsize=10, fontweight='bold')
plt.text(50, y_pos+1.5, 'Raspberry Pi connects to Internet', ha='center', fontsize=8, style='italic')

arrow = FancyArrowPatch((50, y_pos), (50, y_pos-4),
                       arrowstyle='->', mutation_scale=20, linewidth=2, color='black')
ax.add_patch(arrow)

# ==================== PHASE 6: REMOTE CONNECTION ====================
y_pos = 65

box6 = FancyBboxPatch((35, y_pos), 30, 5, boxstyle="round,pad=0.5",
                      facecolor=c_doctor, alpha=0.6, edgecolor='black', linewidth=2)
ax.add_patch(box6)
plt.text(50, y_pos+3.5, 'Step 6: Ophthalmologist Connects Remotely',
         ha='center', fontsize=10, fontweight='bold')
plt.text(50, y_pos+1.5, 'Web interface + Joystick ready', ha='center', fontsize=8, style='italic')

arrow = FancyArrowPatch((50, y_pos), (50, y_pos-4),
                       arrowstyle='->', mutation_scale=20, linewidth=2, color='black')
ax.add_patch(arrow)

# ==================== PHASE 7: COMMUNICATION ESTABLISHMENT ====================
y_pos = 56

box7 = FancyBboxPatch((20, y_pos), 60, 5, boxstyle="round,pad=0.5",
                      facecolor=c_cloud, alpha=0.6, edgecolor='black', linewidth=2)
ax.add_patch(box7)
plt.text(50, y_pos+3.5, 'Step 7: Establish 3-Channel Communication',
         ha='center', fontsize=10, fontweight='bold')
plt.text(50, y_pos+1.5, 'Ch1: Motion Control | Ch2: Image Data | Ch3: Audio/Video',
         ha='center', fontsize=8, style='italic')

arrow = FancyArrowPatch((50, y_pos), (50, y_pos-4),
                       arrowstyle='->', mutation_scale=20, linewidth=2, color='black')
ax.add_patch(arrow)

# ==================== PHASE 8: REMOTE POSITIONING ====================
y_pos = 47

# Create a wider box for this complex step
box8 = FancyBboxPatch((15, y_pos-1), 70, 8, boxstyle="round,pad=0.5",
                      facecolor=c_tech, alpha=0.6, edgecolor='black', linewidth=2)
ax.add_patch(box8)
plt.text(50, y_pos+5, 'Step 8: Remote XYZ Positioning & Alignment',
         ha='center', fontsize=10, fontweight='bold')

# Sub-steps
substep_y = y_pos + 2
plt.text(30, substep_y, '8a: Doctor views live feed', ha='left', fontsize=8)
plt.text(30, substep_y-1.5, '8b: Joystick control → Cloud → Motors', ha='left', fontsize=8)
plt.text(30, substep_y-3, '8c: Platform moves (X/Y/Z axes)', ha='left', fontsize=8)

arrow = FancyArrowPatch((50, y_pos-1), (50, y_pos-5),
                       arrowstyle='->', mutation_scale=20, linewidth=2, color='black')
ax.add_patch(arrow)

# ==================== PHASE 9: IMAGE ACQUISITION ====================
y_pos = 37

box9 = FancyBboxPatch((15, y_pos-1), 70, 8, boxstyle="round,pad=0.5",
                      facecolor=c_tech, alpha=0.6, edgecolor='black', linewidth=2)
ax.add_patch(box9)
plt.text(50, y_pos+5, 'Step 9: Image/Video Acquisition',
         ha='center', fontsize=10, fontweight='bold')

substep_y = y_pos + 2
plt.text(30, substep_y, '9a: Fundus camera captures retinal images', ha='left', fontsize=8)
plt.text(30, substep_y-1.5, '9b: Images transmitted via gRPC protocol', ha='left', fontsize=8)
plt.text(30, substep_y-3, '9c: Real-time display at doctor station', ha='left', fontsize=8)

arrow = FancyArrowPatch((50, y_pos-1), (50, y_pos-5),
                       arrowstyle='->', mutation_scale=20, linewidth=2, color='black')
ax.add_patch(arrow)

# ==================== PHASE 10: ITERATIVE EXAMINATION ====================
y_pos = 27

box10 = FancyBboxPatch((35, y_pos), 30, 5, boxstyle="round,pad=0.5",
                       facecolor=c_doctor, alpha=0.6, edgecolor='black', linewidth=2)
ax.add_patch(box10)
plt.text(50, y_pos+3.5, 'Step 10: Interactive Examination',
         ha='center', fontsize=10, fontweight='bold')
plt.text(50, y_pos+1.5, 'Doctor examines multiple regions', ha='center', fontsize=8, style='italic')

# Decision diamond
arrow = FancyArrowPatch((50, y_pos), (50, y_pos-3),
                       arrowstyle='->', mutation_scale=20, linewidth=2, color='black')
ax.add_patch(arrow)

# ==================== DECISION POINT ====================
y_pos = 19

# Diamond shape for decision
decision_points = [(50, y_pos+3), (55, y_pos), (50, y_pos-3), (45, y_pos)]
decision = mpatches.Polygon(decision_points, facecolor=c_decision,
                           edgecolor='black', linewidth=2, alpha=0.7)
ax.add_patch(decision)
plt.text(50, y_pos+0.5, 'Examination', ha='center', fontsize=8, fontweight='bold')
plt.text(50, y_pos-1, 'Complete?', ha='center', fontsize=8, fontweight='bold')

# Loop back arrow (NO)
arrow_no = FancyArrowPatch((45, y_pos), (20, y_pos),
                          arrowstyle='->', mutation_scale=20, linewidth=2,
                          color='red', linestyle='--')
ax.add_patch(arrow_no)
arrow_no2 = FancyArrowPatch((20, y_pos), (20, 47),
                           arrowstyle='->', mutation_scale=20, linewidth=2,
                           color='red', linestyle='--')
ax.add_patch(arrow_no2)
arrow_no3 = FancyArrowPatch((20, 47), (35, 47),
                           arrowstyle='->', mutation_scale=20, linewidth=2,
                           color='red', linestyle='--')
ax.add_patch(arrow_no3)
plt.text(18, y_pos, 'NO', ha='right', fontsize=8, color='red', fontweight='bold')

# Continue arrow (YES)
arrow_yes = FancyArrowPatch((50, y_pos-3), (50, y_pos-6),
                           arrowstyle='->', mutation_scale=20, linewidth=2, color='green')
ax.add_patch(arrow_yes)
plt.text(52, y_pos-4.5, 'YES', ha='left', fontsize=8, color='green', fontweight='bold')

# ==================== PHASE 11: DIAGNOSIS ====================
y_pos = 9

box11 = FancyBboxPatch((35, y_pos), 30, 5, boxstyle="round,pad=0.5",
                       facecolor=c_doctor, alpha=0.6, edgecolor='black', linewidth=2)
ax.add_patch(box11)
plt.text(50, y_pos+3.5, 'Step 11: Diagnosis & Prescription',
         ha='center', fontsize=10, fontweight='bold')
plt.text(50, y_pos+1.5, 'Doctor analyzes & prescribes treatment', ha='center', fontsize=8, style='italic')

arrow = FancyArrowPatch((50, y_pos), (50, y_pos-4),
                       arrowstyle='->', mutation_scale=20, linewidth=2, color='black')
ax.add_patch(arrow)

# ==================== PHASE 12: COMPLETION ====================
y_pos = 0

box12 = FancyBboxPatch((35, y_pos), 30, 5, boxstyle="round,pad=0.5",
                       facecolor=c_start, alpha=0.7, edgecolor='black', linewidth=2)
ax.add_patch(box12)
plt.text(50, y_pos+3.5, 'Step 12: Patient Receives Treatment Plan',
         ha='center', fontsize=10, fontweight='bold')
plt.text(50, y_pos+1.5, 'Local healthcare worker assists follow-up', ha='center', fontsize=8, style='italic')

plt.tight_layout()
plt.savefig('/Users/cmouliesh/Downloads/workflow_diagram.png', dpi=300, bbox_inches='tight',
            facecolor='white', edgecolor='none')
print("✓ Workflow diagram saved: workflow_diagram.png")
plt.close()
