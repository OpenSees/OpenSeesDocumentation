# Draws the figures of the Elastic Frame Pushover and Elastic Frame Dynamic examples:
#   figures/ElasticFramePushover.png  (a) frame geometry and member sizes, (b) loading,
#                                     (c) FE model with node and element numbering, (d) floor loads
#   figures/ElasticFrameDynamic.png   (a) frame geometry and member sizes, (b) masses, gravity
#                                     loads and ground motion, (c) FE model, (d) fiber section
#   figures/ElasticFrameRoofDisp.png  roof displacement time history, from exampleScripts/disp.out
#                                     (run ElasticFrameTransient.tcl or .py in exampleScripts first)
# Run from anywhere: python ElasticFrameFigures.py

import os
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Circle, Rectangle

here = os.path.dirname(os.path.abspath(__file__))
figDir = os.path.join(here, 'figures')
plt.rcParams.update({'font.family': 'serif', 'font.size': 10})

# geometry (ft)
X = [0.0, 30.0, 60.0, 90.0]     # frame column lines
XG = 120.0                      # gravity column
Y = [0.0, 13.5, 27.0, 40.5]     # floor levels
gcol = '#808080'                # gravity column color
ecol = '#1f3f9f'                # element number color

# loads: floor weights, fractions on frame beams and gravity column, reference lateral loads
numOrthogBays = 4
frameFrac = 1.0 / (2 * numOrthogBays)
gravFrac = 0.5 - frameFrac
loads = {1: 1185.0, 2: 1185.0, 3: 970.0}    # by level above ground
lateral = {1: 90.0, 2: 180.0, 3: 220.0}


def arrow(ax, p0, p1, lw=1.0, color='k', ms=8, style='-|>'):
    ax.annotate('', xy=p1, xytext=p0,
                arrowprops=dict(arrowstyle=style, lw=lw, color=color, shrinkA=0, shrinkB=0, mutation_scale=ms))


def fixed(ax, x):
    ax.plot([x - 2.2, x + 2.2], [0, 0], 'k', lw=1.5)
    for i in range(5):
        xx = x - 2.2 + i * 1.1
        ax.plot([xx, xx - 0.9], [0, -0.9], 'k', lw=0.7)


def pinned(ax, x, color='k'):
    ax.add_patch(Polygon([[x, 0], [x - 1.3, -1.8], [x + 1.3, -1.8]], closed=True, fill=False, ec=color, lw=1.0))
    ax.plot([x - 2.0, x + 2.0], [-1.8, -1.8], color=color, lw=1.0)


def hinge(ax, x, y, color):
    ax.add_patch(Circle((x, y), 0.55, fc='white', ec=color, lw=1.0, zorder=5))


def frame(ax, lw=2.0):
    for x in X:
        ax.plot([x, x], [Y[0], Y[-1]], 'k', lw=lw, solid_capstyle='butt')
    for y in Y[1:]:
        ax.plot([X[0], X[-1]], [y, y], 'k', lw=lw, solid_capstyle='butt')
    for x in X:
        fixed(ax, x)
    ax.plot([XG, XG], [Y[0], Y[-1]], color=gcol, lw=lw, solid_capstyle='butt')
    for y in Y[1:]:
        ax.plot([X[-1], XG], [y, y], color=gcol, lw=0.9, ls=(0, (4, 3)))
    for y in Y:
        if y > 0:
            hinge(ax, XG, y - 0.9, gcol)
        if y < Y[-1]:
            hinge(ax, XG, y + 0.9, gcol)
    pinned(ax, XG, gcol)


def setup(ax, title, xl=(-14, 130), yl=(-6, 50)):
    ax.set_aspect('equal')
    ax.set_xlim(*xl); ax.set_ylim(*yl)
    ax.axis('off')
    ax.set_title(title, fontsize=11)


def panelGeometry(ax):
    setup(ax, '(a) Frame geometry and member sizes', yl=(-8, 54))
    frame(ax)
    cols = ['W14X257', 'W14X311', 'W14X311', 'W14X257']
    for x, s in zip(X, cols):
        ax.text(x, -2.4, s, ha='center', va='top', fontsize=8.5)
    beams = ['W33X118', 'W30X116', 'W24X68']
    for y, s in zip(Y[1:], beams):
        ax.text(45.0, y + 0.6, s, ha='center', va='bottom', fontsize=9)
    ax.text(XG, -2.4, 'gravity\ncolumn', ha='center', va='top', fontsize=8.5, color=gcol)
    ax.text(105.0, Y[2] + 0.6, 'equalDOF', ha='center', va='bottom', fontsize=8, color=gcol)
    # bay dimensions
    yd = 47.5
    for x0, x1 in zip(X[:-1], X[1:]):
        arrow(ax, (x1, yd), (x0, yd), lw=0.8, ms=7, style='<|-|>')
        ax.text((x0 + x1) / 2, yd + 0.6, "30'-0\"", ha='center', va='bottom', fontsize=9)
    for x in X:
        ax.plot([x, x], [Y[-1] + 1.0, yd + 1.2], 'k', lw=0.5)
    arrow(ax, (XG, yd), (X[-1], yd), lw=0.8, ms=7, style='<|-|>', color=gcol)
    ax.text((X[-1] + XG) / 2, yd + 0.6, "30'-0\"", ha='center', va='bottom', fontsize=9, color=gcol)
    ax.plot([XG, XG], [Y[-1] + 1.0, yd + 1.2], color=gcol, lw=0.5)
    # story heights
    xd = -8.0
    for y0, y1 in zip(Y[:-1], Y[1:]):
        arrow(ax, (xd, y1), (xd, y0), lw=0.8, ms=7, style='<|-|>')
        ax.text(xd - 0.8, (y0 + y1) / 2, "13'-6\"", rotation=90, ha='right', va='center', fontsize=9)
    for y in Y[1:]:
        ax.plot([xd - 1.2, X[0] - 1.0], [y, y], 'k', lw=0.5)


def gravityLoads(ax):
    # distributed loads on frame beams
    for i, y in enumerate(Y[1:], start=1):
        top = y + 3.0
        ax.plot([X[0], X[-1]], [top, top], 'b', lw=0.8)
        for x in [X[0] + k * 5.0 for k in range(19)]:
            arrow(ax, (x, top), (x, y + 0.15), lw=0.7, color='b', ms=5)
        ax.text(45.0, top + 0.4, f'$w_{i}$', ha='center', va='bottom', fontsize=10, color='b')
    # gravity column nodal loads
    for i, y in enumerate(Y[1:], start=1):
        arrow(ax, (XG, y + 5.5), (XG, y + 0.2), lw=1.4, color='b', ms=10)
        ax.text(XG + 1.2, y + 3.5, f'$P_{i}$', ha='left', va='center', fontsize=10, color='b')


def panelFE(ax):
    setup(ax, '(c) FE model: node and (element) numbering', yl=(-6, 46))
    frame(ax, lw=1.2)
    node = 1
    for y in Y:
        for x in X:
            ax.plot(x, y, 'ko', ms=3.5, zorder=6)
            ax.text(x - 0.8, y + 0.7, str(node), ha='right', va='bottom', fontsize=9, zorder=7)
            node += 1
    for k, y in enumerate(Y):
        ax.plot(XG, y, 'o', color=gcol, ms=3.5, zorder=6)
        ax.text(XG + 1.2, y + 0.7, str(17 + k), ha='left', va='bottom', fontsize=9, color=gcol, zorder=7)
    ele = 1
    for x in X:
        for y0, y1 in zip(Y[:-1], Y[1:]):
            ax.text(x + 0.9, (y0 + y1) / 2, f'({ele})', ha='left', va='center', fontsize=9, color=ecol)
            ele += 1
    for y in Y[1:]:
        for x0, x1 in zip(X[:-1], X[1:]):
            ax.text((x0 + x1) / 2, y + 0.5, f'({ele})', ha='center', va='bottom', fontsize=9, color=ecol)
            ele += 1
    for y0, y1 in zip(Y[:-1], Y[1:]):
        ax.text(XG + 1.2, (y0 + y1) / 2, f'({ele})', ha='left', va='center', fontsize=9, color=gcol)
        ele += 1


def pushoverFigure():
    fig, axs = plt.subplots(2, 2, figsize=(12.0, 7.2), gridspec_kw=dict(hspace=0.08, wspace=0.05))
    (axA, axB), (axC, axD) = axs
    panelGeometry(axA)

    setup(axB, '(b) Loading', xl=(-18, 130), yl=(-6, 54))
    frame(axB, lw=1.2)
    gravityLoads(axB)
    for i, y in enumerate(Y[1:], start=1):
        arrow(axB, (X[0] - 11.0, y), (X[0] - 0.3, y), lw=1.4, color='r', ms=10)
        axB.text(X[0] - 11.5, y, f'{lateral[i]:.0f}', ha='right', va='center', fontsize=10, color='r')
    axB.text(X[0] - 6.0, Y[-1] + 4.5, 'lateral\n(kips)', ha='center', va='bottom', fontsize=9, color='r')

    panelFE(axC)

    axD.axis('off')
    axD.set_title('(d) Floor loads', fontsize=11)
    rows = []
    for lvl, name in ((3, 'Roof'), (2, '3'), (1, '2')):
        L = loads[lvl]
        rows.append([name, f'{L:.0f}', f'$w_{lvl}$ = {frameFrac * L / 90.0:.3f}', f'$P_{lvl}$ = {gravFrac * L:.1f}', f'{lateral[lvl]:.0f}'])
    hdr = ['Floor', 'Floor\nWeight\n(kips)', 'Frame\nBeams, 1/8\n(kips/ft)', 'Gravity\nColumn, 3/8\n(kips)', 'Lateral\n(kips)']
    tab = axD.table(cellText=rows, colLabels=hdr, loc='upper center', cellLoc='center', bbox=[0.02, 0.42, 0.96, 0.52])
    tab.auto_set_font_size(False); tab.set_fontsize(10)
    for (r, c), cell in tab.get_celld().items():
        cell.set_linewidth(0.6)
        if r == 0:
            cell.set_text_props(weight='bold', fontsize=9)
            cell.set_height(cell.get_height() * 1.7)
    axD.text(0.02, 0.34,
             'Floor weight is the total for the 90 ft x 90 ft building.\n'
             'numOrthogBays = 4: the frame beams carry 1/(2 numOrthogBays) = 1/8\n'
             'of the floor weight, the gravity column 1/2 - 1/8 = 3/8.\n'
             'Lateral loads are reference loads, scaled by the load factor\n'
             'determined in the displacement controlled pushover analysis.',
             ha='left', va='top', fontsize=9.5, transform=axD.transAxes, linespacing=1.5)

    out = os.path.join(figDir, 'ElasticFramePushover.png')
    fig.savefig(out, dpi=150, bbox_inches='tight')
    plt.close(fig)
    print('wrote', out)


def panelFiber(ax):
    # W14X257 fiber section as created by WSection2D: screen horizontal = -z, vertical = y
    d, bf, tf, tw, nff, nfw = 16.4, 16.0, 1.89, 1.18, 4, 8
    y1, z1 = d / 2, bf / 2
    y2 = y1 - tf
    hw = d - 2 * tf
    fc, ec = '#d9d9d9', '#404040'
    ax.set_aspect('equal'); ax.axis('off')
    ax.set_xlim(-17, 21); ax.set_ylim(-11.5, 12.5)
    ax.set_title('(d) Fiber section of a W14X257 column', fontsize=11)
    # flanges: nff fibers through the thickness, one across the width
    for sgn in (1, -1):
        y0 = y2 if sgn > 0 else -y1
        for i in range(nff):
            yb = y0 + i * tf / nff
            ax.add_patch(Rectangle((-z1, yb), bf, tf / nff, fc=fc, ec=ec, lw=0.6))
            ax.plot(0.0, yb + tf / nff / 2, 'k.', ms=3)
    # web: nfw fibers
    for i in range(nfw):
        yb = -y2 + i * hw / nfw
        ax.add_patch(Rectangle((-tw / 2, yb), tw, hw / nfw, fc='#a6a6a6', ec=ec, lw=0.6))
        ax.plot(0.0, yb + hw / nfw / 2, 'k.', ms=3)
    # patch corners I and J of the top flange (z points left, so -z1 is on the right)
    ax.plot([z1, -z1], [y2, y1], 'ro', ms=3.5, zorder=5)
    ax.text(z1 + 0.3, y2 - 0.3, 'I', color='r', ha='left', va='top', fontsize=9)
    ax.text(-z1 - 0.3, y1 + 0.2, 'J', color='r', ha='right', va='bottom', fontsize=9)
    # labels
    ax.annotate('patch rect\n(4 fibers through\nthe thickness)', xy=(z1 - 1.0, y1 - tf / 2), xytext=(12.0, 9.5),
                fontsize=9, ha='left', va='center', arrowprops=dict(arrowstyle='-', lw=0.6))
    ax.annotate('', xy=(z1 - 1.0, -y1 + tf / 2), xytext=(12.0, 8.0), arrowprops=dict(arrowstyle='-', lw=0.6))
    ax.annotate('fiber\n(8 web fibers)', xy=(tw / 2, 0.0), xytext=(12.0, 0.0),
                fontsize=9, ha='left', va='center', arrowprops=dict(arrowstyle='-', lw=0.6))
    # axes
    arrow(ax, (-11.0, -10.0), (-11.0, -6.0), lw=1.0, ms=8)
    arrow(ax, (-11.0, -10.0), (-15.0, -10.0), lw=1.0, ms=8)
    ax.text(-10.6, -6.2, 'y', ha='left', va='center', fontsize=10, style='italic')
    ax.text(-15.0, -10.6, 'z', ha='center', va='top', fontsize=10, style='italic')
    # dimensions
    ax.text(-z1 - 0.6, 0.0, f'd = {d}', rotation=90, ha='right', va='center', fontsize=9)
    ax.text(0.0, -y1 - 0.5, f'$b_f$ = {bf}, $t_f$ = {tf}, $t_w$ = {tw}', ha='center', va='top', fontsize=9)


def dynamicFigure():
    fig, axs = plt.subplots(2, 2, figsize=(12.0, 7.2), gridspec_kw=dict(hspace=0.08, wspace=0.05))
    (axA, axB), (axC, axD) = axs
    panelGeometry(axA)

    setup(axB, '(b) Masses, gravity loads and ground motion', xl=(-18, 130), yl=(-9, 54))
    frame(axB, lw=1.2)
    gravityLoads(axB)
    for i, y in enumerate(Y[1:], start=1):
        for x in X:
            axB.plot(x, y, 'ko', ms=5.5, zorder=6)
        axB.text(X[0] - 1.2, y - 0.5, f'$m_{i}$', ha='right', va='top', fontsize=10)
    arrow(axB, (30.0, -6.0), (60.0, -6.0), lw=1.4, color='r', ms=10, style='<|-|>')
    axB.text(62.0, -6.0, r'$\ddot{u}_g$ (El Centro)', ha='left', va='center', fontsize=10, color='r')

    panelFE(axC)
    panelFiber(axD)

    out = os.path.join(figDir, 'ElasticFrameDynamic.png')
    fig.savefig(out, dpi=150, bbox_inches='tight')
    plt.close(fig)
    print('wrote', out)


def roofDispFigure():
    dispFile = os.path.join(here, 'exampleScripts', 'disp.out')
    if not os.path.exists(dispFile):
        print('skipping ElasticFrameRoofDisp.png:', dispFile, 'not found, run ElasticFrameTransient first')
        return
    data = np.loadtxt(dispFile)
    t, u = data[:, 0], data[:, 1]
    k = np.argmax(np.abs(u))
    with plt.rc_context({'font.family': 'sans-serif'}):
        fig, ax = plt.subplots(figsize=(9.6, 4.32))
        ax.plot(t, u, color='#1f5fa8', lw=1.3)
        ax.axhline(0.0, color='k', lw=0.6)
        ax.plot(t[k], u[k], 'o', color='#c0392b', ms=5)
        ax.annotate(f'peak {abs(u[k]):.2f} in at t = {t[k]:.2f} s', xy=(t[k], u[k]), xytext=(t[k] + 3.0, u[k]),
                    va='center', fontsize=10, arrowprops=dict(arrowstyle='-', lw=0.6))
        ax.set_xlim(0.0, t[-1])
        ax.set_xlabel('Time (sec)')
        ax.set_ylabel('Roof displacement (in)')
        ax.grid(True, alpha=0.35)
        fig.tight_layout()
        out = os.path.join(figDir, 'ElasticFrameRoofDisp.png')
        fig.savefig(out, dpi=100)
        plt.close(fig)
    print('wrote', out)


if __name__ == '__main__':
    pushoverFigure()
    dynamicFigure()
    roofDispFigure()
