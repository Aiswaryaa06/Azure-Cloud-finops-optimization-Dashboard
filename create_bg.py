import matplotlib.pyplot as plt
import matplotlib.patches as patches

# Create a 1920x1080 figure
fig, ax = plt.subplots(figsize=(19.2, 10.8), dpi=100)
ax.set_xlim(0, 1920)
ax.set_ylim(1080, 0) # Inverted Y-axis to match top-down coordinates
ax.axis('off')
fig.subplots_adjust(left=0, right=1, top=1, bottom=0)

# Main Background
ax.add_patch(patches.Rectangle((0, 0), 1920, 1080, facecolor='#F3F4F6'))

# Left Sidebar
ax.add_patch(patches.Rectangle((0, 70), 250, 1010, facecolor='#132337'))

# Sidebar Active Menu Item
ax.add_patch(patches.FancyBboxPatch((15, 90), 220, 50, boxstyle="round,pad=0.1,rounding_size=6", facecolor='#0078D4', edgecolor='none'))

# Top Header
ax.add_patch(patches.Rectangle((0, 0), 1920, 70, facecolor='#0B1A30'))

# 4 White Content Panels
ax.add_patch(patches.FancyBboxPatch((270, 90), 800, 470, boxstyle="round,pad=0.1,rounding_size=8", facecolor='#FFFFFF', edgecolor='#E5E7EB'))
ax.add_patch(patches.FancyBboxPatch((1090, 90), 800, 470, boxstyle="round,pad=0.1,rounding_size=8", facecolor='#FFFFFF', edgecolor='#E5E7EB'))
ax.add_patch(patches.FancyBboxPatch((270, 580), 800, 470, boxstyle="round,pad=0.1,rounding_size=8", facecolor='#FFFFFF', edgecolor='#E5E7EB'))
ax.add_patch(patches.FancyBboxPatch((1090, 580), 800, 470, boxstyle="round,pad=0.1,rounding_size=8", facecolor='#FFFFFF', edgecolor='#E5E7EB'))

# Text - Header
plt.text(30, 45, "Azure Cloud Cost Optimization & FinOps Analytics Dashboard", fontsize=24, fontweight='bold', color='white', family='sans-serif', va='center')

# Text - Sidebar
plt.text(35, 115, "Overview", fontsize=16, fontweight='bold', color='white', family='sans-serif', va='center')
plt.text(35, 180, "Resource Optimization", fontsize=16, color='#A0ABC0', family='sans-serif', va='center')
plt.text(35, 230, "Cost Anomalies", fontsize=16, color='#A0ABC0', family='sans-serif', va='center')
plt.text(35, 280, "Savings Recommendations", fontsize=16, color='#A0ABC0', family='sans-serif', va='center')

# Text - Section 1
plt.text(300, 130, "1. EXECUTIVE OVERVIEW", fontsize=18, fontweight='bold', color='#0078D4', family='sans-serif', va='center')
plt.text(300, 155, "High level summary of Azure cloud spending", fontsize=14, color='#605E5C', family='sans-serif', va='center')

# Text - Section 2
plt.text(1120, 130, "2. RESOURCE OPTIMIZATION", fontsize=18, fontweight='bold', color='#0078D4', family='sans-serif', va='center')
plt.text(1120, 155, "Identify underutilized and over-provisioned resources", fontsize=14, color='#605E5C', family='sans-serif', va='center')

# Text - Section 3
plt.text(300, 620, "3. COST ANOMALY DETECTION", fontsize=18, fontweight='bold', color='#0078D4', family='sans-serif', va='center')
plt.text(300, 645, "Detect unusual spikes and investigate root causes", fontsize=14, color='#605E5C', family='sans-serif', va='center')

# Text - Section 4
plt.text(1120, 620, "4. FINOPS SAVINGS RECOMMENDATIONS", fontsize=18, fontweight='bold', color='#0078D4', family='sans-serif', va='center')
plt.text(1120, 645, "Actionable recommendations to optimize cloud spend", fontsize=14, color='#605E5C', family='sans-serif', va='center')

plt.savefig('dashboard_bg_final.png', dpi=100)
print("PNG background generated successfully!")
