# Plot the results recorded by freeField3D.tcl or freeField3D.py
# (Python replacement for the Matlab and GiD post-processing used in the original example).
#
#   python plotResults.py            # results in the current directory
#   python plotResults.py dirName    # results in another directory
#
# Figure 1: surface displacement in the direction of shaking (u, x) and down the slope
#           (w, z), relative to the base, and the excess pore pressure ratio in the middle
#           of the liquefiable layer.
# Figure 2: profiles of down-slope displacement and excess pore pressure ratio at
#           several times.
# The mesh is read from nodes.out, written by the analysis.

import os
import sys
import numpy as np
import matplotlib.pyplot as plt

d = sys.argv[1] if len(sys.argv) > 1 else '.'

# depth (m) at which the pore pressure ratio is plotted in Figure 1 (middle of layer 2)
ruDepth = 6.0
# times (s) at which the profiles are plotted in Figure 2
plotTimes = [5, 10, 15, 20, 25, 30, 40]


def load(name):
    data = np.loadtxt(os.path.join(d, name))
    return data[:, 0], data[:, 1:]


# mesh: one node per level (the first of the four, at x = z = 0) and the element centers.
# The recorders use -nodeRange 1 nNodeT, so recorder column i is node tag i+1.
nodes = np.loadtxt(os.path.join(d, 'nodes.out'))
nodes = nodes[np.argsort(nodes[:, 0])]
soilThick = nodes[:, 2].max()
level = np.arange(0, len(nodes), 4)           # column of the first node of each level
depthNode = soilThick - nodes[level, 2]
depthEle = 0.5 * (depthNode[:-1] + depthNode[1:])

t, disp = load('displacement.out')
_, pwp = load('porePressure.out')
_, stress = load('stress.out')

# displacements relative to the base: u in x (shaking), w in z (down the slope)
u = disp[:, 3 * level] - disp[:, [0]]
w = disp[:, 3 * level + 2] - disp[:, [2]]

# excess pore pressure ratio: change in pore pressure over the initial vertical effective
# stress (3D PressureDependMultiYield02 stress: sxx syy szz sxy syz sxz ratio)
sigV0 = -stress[0, 1::7]
sigV0Node = np.interp(depthNode, depthEle[::-1], sigV0[::-1])
with np.errstate(divide='ignore', invalid='ignore'):
    ru = (pwp[:, level] - pwp[[0]][:, level]) / sigV0Node

#---FIGURE 1: surface displacements and pore pressure ratio
fig, ax = plt.subplots(2, 1, figsize=(9, 6.5), sharex=True)
ax[0].plot(t, u[:, -1], label='u (direction of shaking)')
ax[0].plot(t, w[:, -1], label='w (down slope)')
ax[0].set_ylabel('Surface displacement\nrelative to base (m)')
ax[0].legend()
n = np.argmin(abs(depthNode - ruDepth))
ax[1].plot(t, ru[:, n])
ax[1].set_ylabel(f'Excess pore pressure\nratio at {depthNode[n]:g} m depth')
ax[1].set_xlabel('Time (s)')
ax[1].set_ylim(-0.2, 1.1)
for a in ax:
    a.grid(True, alpha=0.3)
fig.tight_layout()
fig.savefig('siteResponse3Dsurface.png', dpi=150)

#---FIGURE 2: profiles at several times
fig, ax = plt.subplots(1, 2, figsize=(10, 6), sharey=True)
colors = plt.cm.viridis(np.linspace(0, 0.9, len(plotTimes)))
for c, tp in zip(colors, plotTimes):
    k = np.argmin(abs(t - tp))
    ax[0].plot(w[k], depthNode, color=c, label=f't = {t[k]:.0f} s')
    ax[1].plot(ru[k], depthNode, color=c)
ax[0].invert_yaxis()
ax[0].set_xlabel('Down-slope displacement w (m)')
ax[0].set_ylabel('Depth (m)')
ax[0].legend()
ax[1].set_xlabel('Excess pore pressure ratio')
ax[1].set_xlim(-0.2, 1.1)
for a in ax:
    a.grid(True, alpha=0.3)
fig.tight_layout()
fig.savefig('siteResponse3Dprofiles.png', dpi=150)

plt.show()
