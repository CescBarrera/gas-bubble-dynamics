#!/usr/bin/env python3
"""Genera les figures del projecte a partir de les equacions del main.tex."""
from pathlib import Path
import math
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
from matplotlib.ticker import FuncFormatter

OUT = Path(__file__).resolve().parent

# ---------------------------------------------------------------------------
# Figura 1. Camp potencial deduït de phi = - U R^3 cos(theta) / (2 r^2).
# En coordenades cartesianes del pla meridià (x,z):
# u_x/U = 3 x z / (2 r^5), u_z/U = (2 z^2 - x^2)/(2 r^5),
# amb totes les coordenades normalitzades per R.
# ---------------------------------------------------------------------------
lim = 4.5
n = 220
x = np.linspace(-lim, lim, n)
z = np.linspace(-lim, lim, n)
X, Z = np.meshgrid(x, z)
r2 = X**2 + Z**2
r = np.sqrt(r2)
mask = r <= 1.02
safe_r = np.where(mask, np.nan, r)
ux = (3.0 * X * Z) / (2.0 * safe_r**5)
uz = (2.0 * Z**2 - X**2) / (2.0 * safe_r**5)
# Stream function psi/(U R^2) = x^2 / (2 r^3).
psi = (X**2) / (2.0 * safe_r**3)
psi = np.ma.masked_where(mask, psi)

fig, ax = plt.subplots(figsize=(10.2, 7.0), constrained_layout=True)
levels = [0.006, 0.010, 0.016, 0.024, 0.036, 0.052, 0.075, 0.105, 0.145, 0.20, 0.28, 0.38]
ax.contour(X, Z, psi, levels=levels, linewidths=1.0)
# Normalized direction field keeps arrows legible close to the sphere.
mag = np.sqrt(ux**2 + uz**2)
uxn = ux / mag
uzn = uz / mag
step = 15
ax.quiver(X[::step, ::step], Z[::step, ::step],
          uxn[::step, ::step], uzn[::step, ::step],
          pivot='mid', scale=28, width=0.0022)
ax.add_patch(Circle((0, 0), 1.0, facecolor='0.88', edgecolor='black', linewidth=1.6, zorder=5))
ax.text(0, 0, 'Esfera', ha='center', va='center', fontsize=11, zorder=6)
# Llegenda de direcció situada en una caixa pròpia, fora de les línies de corrent.
# L'eix vertical del pla meridià és z; per tant, l'orientació cap amunt és +e_z.
ax.text(0.025, 0.965,
        r'$\uparrow\quad \mathbf{U}=U\,\mathbf{e}_z$  (direcció $+z$)',
        transform=ax.transAxes, ha='left', va='top', fontsize=10.5,
        bbox=dict(boxstyle='round,pad=0.35', facecolor='white',
                  edgecolor='0.45', alpha=0.96), zorder=10)
ax.set_xlim(-lim, lim)
ax.set_ylim(-lim, lim)
ax.set_aspect('equal', adjustable='box')
ax.set_xlabel(r'$x/R$')
ax.set_ylabel(r'$z/R$')
ax.set_title('Camp potencial instantani d’una esfera en translació')
ax.grid(True, alpha=0.22)
fig.savefig(OUT / 'camp_potencial.png', dpi=240)
plt.close(fig)

# ---------------------------------------------------------------------------
# Figura 2. Solució de relaxació du_b/dt + K u_b = K u_m + G.
# Exactament els paràmetres i la condició inicial descrits al document.
# ---------------------------------------------------------------------------
R = 50e-6
rho_f = 1060.0
rho_g = 1.2
mu = 3.5e-3
g = 9.81
u_m = 0.5
V = 4.0 * math.pi * R**3 / 3.0
m_b = rho_g * V
m_a = 0.5 * rho_f * V
M = m_b + m_a
xi = 6.0 * math.pi * mu * R   # coeficient de fricció de Stokes (xi al document)
K = xi / M
G = (rho_g - rho_f) * V * g / M
u_T = u_m + G / K
u_b0 = u_m

t_ms = np.linspace(0.0, 0.42, 500)
t_s = t_ms * 1e-3
u_b = u_T + (u_b0 - u_T) * np.exp(-K * t_s)

fig, ax = plt.subplots(figsize=(9.2, 5.4), constrained_layout=True)
ax.plot(t_ms, u_b, linewidth=2.2, label=r'$u_b(t)$')
ax.axhline(u_T, linestyle='--', linewidth=1.5,
           label=rf'$u_T={u_T:.5f}'.replace('.', ',') + r'\ \mathrm{m/s}$')
ax.scatter([0], [u_b0], zorder=4, label=rf'$u_b(0)=u_m={u_m:.3f}'.replace('.', ',') + r'\ \mathrm{m/s}$')
ax.set_xlabel('Temps (ms)')
ax.set_ylabel('Velocitat de la bombolla (m/s)')
ax.set_title('Relaxació translacional en un flux constant')
ax.grid(True, alpha=0.25)
ax.set_xlim(0.0, 0.42)
ax.set_xticks(np.arange(0.0, 0.41, 0.1))
ax.set_ylim(u_T - 0.00007, u_b0 + 0.00007)
ax.xaxis.set_major_formatter(FuncFormatter(lambda value, pos: f'{value:.1f}'.replace('.', ',')))
ax.yaxis.set_major_formatter(FuncFormatter(lambda value, pos: f'{value:.5f}'.replace('.', ',')))
ax.legend(loc='best', frameon=True)
fig.savefig(OUT / 'grafica_transitori.png', dpi=240)
plt.close(fig)

print(f'Figures generated in {OUT}')
print(f'K={K:.3f} 1/s, tau={1/K:.8e} s, G={G:.5f} m/s^2, uT={u_T:.8f} m/s')
