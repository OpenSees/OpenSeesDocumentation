# Plot the results recorded by freeFieldEffective.tcl or freeFieldEffective.py
# (Python replacement for the GiD post-processing used in the original example).
#
#   python plotResults.py                 # results in the current directory
#   python plotResults.py flat slope      # compare runs in several directories
#
# Figure 1 compares the lateral displacement of the soil column (relative to the
# base) for every directory given. A summary figure of the stress, strain and
# excess pore pressure response at three depths is made for each directory.
# The mesh is read from cornerNodes.out, written by the analysis.

import os
import sys
import numpy as np
import matplotlib.pyplot as plt

dirs = sys.argv[1:] or ['.']

# depths (m) at which the element response is summarized
plotDepths = [3.0, 7.0, 16.0]


def load(d, name):
    data = np.loadtxt(os.path.join(d, name))
    return data[:, 0], data[:, 1:]


def mesh(d):
    """Return the recorder columns of the left-side corner nodes (base to surface),
    their depths, and the depths of the element centers."""
    nodes = np.loadtxt(os.path.join(d, 'cornerNodes.out'))
    soilThick = nodes[:, 2].max()
    left = np.where(nodes[:, 1] == 0.0)[0]
    left = left[np.argsort(nodes[left, 2])]
    depthNode = soilThick - nodes[left, 2]
    # the corner nodes on one side are at the top and bottom of each element
    depthEle = 0.5 * (depthNode[:-1] + depthNode[1:])
    return left, depthNode, depthEle


def label(d):
    return 'results' if d == '.' else d


#---FIGURE 1: lateral displacement relative to the base
fig, ax = plt.subplots(1, 2, figsize=(11, 5), gridspec_kw={'width_ratios': [1, 2]})
for d in dirs:
    left, depthNode, _ = mesh(d)
    t, disp = load(d, 'displacement.out')
    ux = disp[:, 0::2]
    rel = ux[:, left] - ux[:, [left[0]]]
    ax[0].plot(rel[-1], depthNode, label=label(d))
    ax[1].plot(t, rel[:, -1], label=label(d))
ax[0].invert_yaxis()
ax[0].set_xlabel('Residual horizontal displacement (m)')
ax[0].set_ylabel('Depth (m)')
ax[1].set_xlabel('Time (s)')
ax[1].set_ylabel('Surface displacement relative to base (m)')
for a in ax:
    a.grid(True, alpha=0.3)
    if len(dirs) > 1:
        a.legend()
fig.tight_layout()
fig.savefig('siteResponseDisplacement.png', dpi=150)

#---SUMMARY FIGURES: response at the selected depths
for d in dirs:
    left, depthNode, depthEle = mesh(d)
    t, stress = load(d, 'stress.out')
    _, strain = load(d, 'strain.out')
    tp, pwp = load(d, 'porePressure.out')

    # 2D PressureDependMultiYield02 output: stress = sxx syy szz sxy ratio, strain = exx eyy gxy
    sigV = -stress[:, 1::5]
    tau = stress[:, 3::5]
    gam = strain[:, 2::3]

    fig, ax = plt.subplots(len(plotDepths), 3, figsize=(13, 3.2 * len(plotDepths)))
    for r, depth in enumerate(plotDepths):
        e = np.argmin(abs(depthEle - depth))
        n = left[np.argmin(abs(depthNode - depth))]

        # excess pore pressure ratio, relative to the initial vertical effective stress
        ru = (pwp[:, n] - pwp[0, n]) / sigV[0, e]

        ax[r, 0].plot(100 * gam[:, e], tau[:, e], lw=0.7)
        ax[r, 0].set_ylabel(f'depth {depth:g} m\nShear stress (kPa)')
        ax[r, 1].plot(sigV[:, e], tau[:, e], lw=0.7)
        ax[r, 2].plot(tp, ru, lw=0.7)
        ax[r, 2].set_ylim(-0.2, 1.1)
        for a in ax[r]:
            a.grid(True, alpha=0.3)
    ax[-1, 0].set_xlabel('Shear strain (%)')
    ax[-1, 1].set_xlabel('Vertical effective stress (kPa)')
    ax[-1, 2].set_xlabel('Time (s)')
    ax[0, 2].set_title('Excess pore pressure ratio')
    ax[0, 0].set_title('Stress-strain')
    ax[0, 1].set_title('Stress path')
    fig.suptitle(label(d))
    fig.tight_layout()
    name = 'siteResponseSummary.png' if d == '.' else f'siteResponseSummary_{os.path.basename(os.path.normpath(d))}.png'
    fig.savefig(name, dpi=150)

plt.show()
