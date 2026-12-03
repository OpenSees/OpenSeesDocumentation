# Builds figures/EffStressSiteModelMesh.png for effectiveStressSiteResponse.rst:
# the soil profile (original wiki figure) beside the finite element model.
#   python EffStressSiteModelFigure.py figures
import sys
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.image as mpimg
from matplotlib.patches import Rectangle, ConnectionPatch

figDir = sys.argv[1]
H, W, h = 30.0, 2.0, 0.5
layers = [(0, 20, '#d9c7a0', 'Layer 1: dense sand'),
          (20, 28, '#a9c8e8', 'Layer 2: loose sand (saturated)'),
          (28, 30, '#e8dcc0', 'Layer 3: loose sand (dry)')]
wt = 28.0

fig = plt.figure(figsize=(12, 6.8))
axP = fig.add_axes([0.00, 0.06, 0.36, 0.82])
axM = fig.add_axes([0.44, 0.10, 0.13, 0.78])
axZ = fig.add_axes([0.67, 0.42, 0.31, 0.44])

# (a) soil profile from the original example
axP.imshow(mpimg.imread(f'{figDir}/EffStressSiteModel.png'))
axP.axis('off')
axP.set_title('(a) Soil profile', fontsize=11)

# (b) full mesh: 60 elements, each 2 m x 0.5 m
for y0, y1, c, lab in layers:
    axM.add_patch(Rectangle((0, y0), W, y1 - y0, fc=c, ec='none', label=lab))
for y in np.arange(0, H + h / 2, h):
    axM.plot([0, W], [y, y], 'k', lw=0.3)
for y in (0, 20, 28, 30):
    axM.plot([0, W], [y, y], 'k', lw=1.0)
axM.plot([0, 0], [0, H], 'k', lw=1.0)
axM.plot([W, W], [0, H], 'k', lw=1.0)
axM.plot([-0.3, W + 0.3], [wt, wt], 'b--', lw=1)
axM.text(W + 0.35, wt, 'water table', color='b', va='center', fontsize=8)
# dashpot at the base
axM.plot([-1.2, -0.75], [0, 0], 'k', lw=1)
axM.add_patch(Rectangle((-0.75, -0.25), 0.5, 0.5, fc='w', ec='k', lw=1))
axM.plot([-0.55, -0.55], [-0.2, 0.2], 'k', lw=1)
axM.plot([-0.55, 0], [0, 0], 'k', lw=1)
axM.plot([-1.2, -1.2], [-0.5, 0.5], 'k', lw=2)
axM.text(-0.5, -0.9, 'Lysmer\ndashpot', ha='center', va='top', fontsize=8)
# vertical support at the base
for x in (0, 1, 2):
    axM.plot([x - 0.12, x, x + 0.12, x - 0.12], [-0.45, 0, -0.45, -0.45], 'k', lw=0.8)
axM.set_xlim(-1.4, W + 2.4)
axM.set_ylim(-2.5, H + 0.5)
axM.set_xticks([0, 2])
axM.set_ylabel('Elevation (m)')
axM.set_xlabel('x (m)')
for s in ('top', 'right'):
    axM.spines[s].set_visible(False)
axM.set_title('(b) Finite element model\n(60 elements, 365 nodes)', fontsize=11)

# (c) detail of the top two elements
y0 = 29.0
axZ.add_patch(Rectangle((0, y0), W, H - y0, fc=layers[2][2], ec='none', zorder=0))
for yy in (y0, y0 + h, y0 + 2 * h):
    axZ.plot([0, W], [yy, yy], 'k', lw=1)
axZ.plot([0, 0], [y0, H], 'k', lw=1)
axZ.plot([W, W], [y0, H], 'k', lw=1)
xs = np.array([0, 1, 2])
ys = np.arange(y0, H + 1e-9, h / 2)
for k, yy in enumerate(ys):
    for x in xs:
        corner = (x != 1) and (k % 2 == 0)
        axZ.plot(x, yy, 'o', ms=9 if corner else 7,
                 mfc='tab:blue' if corner else 'tab:red', mec='k', zorder=3)
# periodic boundary: equalDOF ties between nodes at the same elevation
for yy in ys:
    axZ.plot([-0.45, 0], [yy, yy], color='tab:green', lw=1.2, ls='--')
    axZ.plot([W, W + 0.45], [yy, yy], color='tab:green', lw=1.2, ls='--')
axZ.plot([], [], 'o', mfc='tab:blue', mec='k', ms=9, label='corner node: ux, uy, p (ndf 3)')
axZ.plot([], [], 'o', mfc='tab:red', mec='k', ms=7, label='interior node: ux, uy (ndf 2)')
axZ.plot([], [], '--', color='tab:green', label='left and right nodes at the same elevation\ntied with equalDOF 1 2 (periodic boundary)')
for y0_, y1_, c, lab in layers:
    axZ.add_patch(Rectangle((0, 0), 0, 0, fc=c, label=lab))
axZ.set_xlim(-0.8, W + 0.8)
axZ.set_ylim(y0 - 0.15, H + 0.15)
axZ.set_aspect('equal')
axZ.set_yticks([29.0, 29.5, 30.0])
axZ.set_xticks([0, 1, 2])
axZ.set_title('(c) Detail: top two 9_4_QuadUP elements', fontsize=11)
axZ.legend(loc='upper center', bbox_to_anchor=(0.5, -0.18), fontsize=8.5, frameon=False)
for s in ('top', 'right'):
    axZ.spines[s].set_visible(False)

# link the detail to the mesh
for yy in (y0, H):
    fig.add_artist(ConnectionPatch((W, yy), (-0.8, yy), 'data', 'data', axesA=axM, axesB=axZ,
                                   color='0.5', lw=0.6, ls=':'))
fig.savefig(f'{figDir}/EffStressSiteModelMesh.png', dpi=150)
