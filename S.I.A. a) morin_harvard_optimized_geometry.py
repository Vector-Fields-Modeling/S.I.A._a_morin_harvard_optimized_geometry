import matplotlib 
matplotlib.use('TkAgg') # Forces the correct external interactive window 
import numpy as np 
import matplotlib.pyplot as plt 
from mpl_toolkits.mplot3d import Axes3D 

# ===================================================================== 
# 1. VACUUM EXPERIMENT PARAMETERS
# ===================================================================== 
a = 1.0 # Electrode scale constant (longitudinal dimension) 
V_electrode = 50000 
eps0 = 8.854e-12 

# ===================================================================== 
# 2. GENERATION OF THE DAVID MORIN (HARVARD UNIVERSITY, 2002) OPTIMIZED GEOMETRY (3D)
# ===================================================================== 
num_x = 60 
num_theta = 60 
x_vals = np.linspace(1e-5, a, num_x) 
theta_vals = np.linspace(0, 2 * np.pi, num_theta) 
X = np.zeros((num_x, num_theta)) 
Y = np.zeros((num_x, num_theta)) 
Z = np.zeros((num_x, num_theta)) 

for i, x in enumerate(x_vals): 
    r_transverse = np.sqrt((a**(4/3)) * (x**(2/3)) - x**2) 
    X[i, :] = x 
    Y[i, :] = r_transverse * np.cos(theta_vals) 
    Z[i, :] = r_transverse * np.sin(theta_vals) 

# ===================================================================== 
# 3. CALCULATION OF THE COMPARATIVE SPHERE (COINCIDENCE AT POINT P) 
# ===================================================================== 
d_sphere = (1.6)**(1/3) * a # Equivalent diameter (~1.17 * a) 
sphere_radius = d_sphere / 2 
sphere_center_x = sphere_radius 
sphere_angles = np.linspace(0, 2 * np.pi, 200) 
sphere_x = sphere_center_x + sphere_radius * np.cos(sphere_angles) 
sphere_y = sphere_radius * np.sin(sphere_angles) 

# ===================================================================== 
# 4. ELECTRIC FIELD OBSERVATION GRID IN THE X-Y PLANE (Z = 0) 
# ===================================================================== 
grid_x, grid_y = np.meshgrid(np.linspace(-0.3, 1.3, 40), np.linspace(-0.9, 0.9, 40)) 
Ex = np.zeros_like(grid_x) 
Ey = np.zeros_like(grid_y) 
xq_flattened = X.flatten() 
yq_flattened = Y.flatten() 
zq_flattened = Z.flatten() 

for xq, yq, zq in zip(xq_flattened, yq_flattened, zq_flattened): 
    rx = grid_x - xq 
    ry = grid_y - yq 
    rz = 0.0 - zq 
    r_magnitude3 = (rx**2 + ry**2 + rz**2 + 1e-3)**(1.5) 
 
    Ex += rx / r_magnitude3 
    Ey += ry / r_magnitude3 

E_magnitude = np.sqrt(Ex**2 + Ey**2) 

# ===================================================================== 
# 5. FINAL LAYOUT GRAPHICAL RENDERING 
# ===================================================================== 
plt.rcParams['savefig.dpi'] = 300
fig = plt.figure(figsize=(15, 7.5), dpi=100) 

# Centered title at the top 
fig.suptitle("Electric Field Simulation in Vacuum: Optimized Geometry Electrode (David Morin, Harvard University, 2002 Model)",
             fontsize=14, fontweight='bold', y=0.96) 

# --- SUBPLOT 1: The Interactive 3D Object ---
ax1 = fig.add_subplot(121, projection='3d') 
surface = ax1.plot_surface(X, Y, Z, cmap='YlOrBr', edgecolor='none', alpha=0.85, antialiased=True) 
ax1.scatter(0, 0, 0, color='red', s=120, label='Point P (Focus)', zorder=10) 
ax1.set_title("Real Electrode Geometry (1:1:1 Scale)", fontsize=11, fontweight='semibold', pad=10) 
ax1.set_xlabel("X-Axis (Length)") 
ax1.set_ylabel("Y-Axis (Height)") 
ax1.set_zlabel("Z-Axis (Depth)") 

limits = [-0.9, 1.3] 
ax1.set_xlim(limits) 
ax1.set_ylim(limits) 
ax1.set_zlim(limits) 
ax1.set_box_aspect((1, 1, 1)) 
ax1.view_init(elev=15, azim=-90) 
ax1.legend(loc="upper left") 

# --- SUBPLOT 2: Gradient, Corrected Sphere, and Dimensions --- 
ax2 = fig.add_subplot(122) 
contour = ax2.contourf(grid_x, grid_y, np.log1p(E_magnitude), cmap='jet', levels=100) 
ax2.quiver(grid_x, grid_y, Ex/E_magnitude, Ey/E_magnitude, color='white', alpha=0.3, scale=25) 

# Real geometric profile (Solid black line) 
profile_y = np.sqrt((a**(4/3)) * (x_vals**(2/3)) - x_vals**2) 
ax2.plot(x_vals, profile_y, 'k-', linewidth=2.5, label='Optimized Profile (David Morin, Harvard University, 2002)')
ax2.plot(x_vals, -profile_y, 'k-', linewidth=2.5) 

# Superposition of the equivalent sphere coinciding at P 
ax2.plot(sphere_x, sphere_y, 'k--', linewidth=1.8, label='Equivalent Sphere') 
ax2.scatter(0, 0, color='red', s=120, zorder=5, label='Point P (Common Focus)') 
ax2.legend(fontsize=12, loc='upper left', bbox_to_anchor=(0.02, 0.98))

# ----------------------------------------------------------------- 
# SPECIFIC VECTORIAL DIMENSIONS (0.85d and 1.06d) 
# ----------------------------------------------------------------- 
# Horizontal dimension of the object (0.85d) 
ax2.annotate('', xy=(0, -0.73), xytext=(a, -0.73), 
             arrowprops=dict(arrowstyle='<->', color='black', linewidth=1.2)) 
ax2.text(a/2, -0.81, '0.85 d', horizontalalignment='center', fontsize=12, fontweight='bold') 

# Vertical dimension of the object (1.06d) 
y_max_index = np.argmax(profile_y) 
x_y_max = x_vals[y_max_index] 
y_max_val = profile_y[y_max_index] 
ax2.annotate('', xy=(x_y_max, -y_max_val), xytext=(x_y_max, y_max_val), 
             arrowprops=dict(arrowstyle='<->', color='black', linewidth=1.2)) 
ax2.text(x_y_max + 0.05, 0, '1.06 d', verticalalignment='center', fontsize=12, fontweight='bold') 
# ----------------------------------------------------------------- 

ax2.set_title("Field Concentration and Spherical Deviation", fontsize=11, fontweight='semibold', pad=10) 
ax2.set_xlabel("X-Axis (Length)", fontsize=14) 
ax2.set_ylabel("Y-Axis (Height)", rotation=270, fontsize=14, labelpad=20) 
ax2.set_xlim(-0.3, 1.3) 
ax2.set_ylim(-0.9, 0.9)
ax2.tick_params(axis='both', labelsize=12) 
ax2.set_aspect('equal', adjustable='box') 
ax2.autoscale(False) 
ax2.grid(True, linestyle='--', alpha=0.5) 

# Legend relocated to the top right 
ax2.legend(loc="upper right") 

cbar = fig.colorbar(contour, ax=ax2, orientation='vertical') 
cbar.set_label('Electric Field Intensity ln(E)', rotation=270, labelpad=20, fontsize=14)
cbar.ax.tick_params(labelsize=12) 

# Optimal subplot layout for your monitor 
plt.subplots_adjust(left=0.02, bottom=0.12, right=0.96, top=0.88, wspace=0.15, hspace=0.2) 
plt.get_current_fig_manager().window.wm_geometry("+15+5") 
plt.show() 
