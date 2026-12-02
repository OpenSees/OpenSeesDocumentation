# Draws the section figure of the Moment Curvature example:
#   figures/MomentCurvature/MomentCurvatureSection.png
# (a) section dimensions and (b) fiber discretization, side by side.
# Run from anywhere: python MomentCurvatureFigures.py

import os
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'figures', 'MomentCurvature')

# section: depth (y), width (z), cover
D, W, c = 24.0, 15.0, 1.5
y1, z1 = D/2, W/2

core, cov = '#d9d9d9', '#a6a6a6'   # fill colors of core and cover fibers
plt.rcParams.update({'font.family': 'serif', 'font.size': 10})


# screen coords: horizontal = -z (z points left), vertical = y
def S(y, z):
    return (-z, y)


def arrow(ax, p0, p1, style='-|>', lw=1.0, ms=None):
    props = dict(arrowstyle=style, lw=lw, color='k', shrinkA=0, shrinkB=0)
    if ms: props['mutation_scale'] = ms
    ax.annotate('', xy=p1, xytext=p0, arrowprops=props)


def dim(ax, p0, p1, txt='', off=(0, 0), rot=0, fs=9):
    arrow(ax, p0, p1, style='<|-|>', lw=0.8, ms=7)
    if txt:
        mx, my = (p0[0]+p1[0])/2, (p0[1]+p1[1])/2
        ax.text(mx+off[0], my+off[1], txt, ha='center', va='center', rotation=rot, fontsize=fs)


def draw_dimensions(ax):
    ax.add_patch(Rectangle((-z1, -y1), W, D, fill=False, ls='--', lw=1))
    ax.add_patch(Rectangle((-z1+c, -y1+c), W-2*c, D-2*c, fill=False, ls='--', lw=1))

    # axes
    arrow(ax, (0, 0), (0, 14.3)); ax.text(0.4, 14.3, 'y', va='top')
    arrow(ax, (0, 0), (-10.0, 0)); ax.text(-10.0, 0.4, 'z', va='bottom')

    ax.text(0, y1-c/2, 'Unconfined Region', ha='center', va='center', fontsize=9,
            bbox=dict(fc='white', ec='none', pad=0.5), zorder=6)
    ax.text(2.2, 3.0, 'Confined\nRegion', ha='center', va='center', fontsize=9)

    # width (z) along the top
    yt = y1+3.2
    for zz in (-z1, -z1+c, z1-c, z1):
        ax.plot([zz, zz], [y1+0.3, yt+0.6], 'k', lw=0.6)
    dim(ax, (-z1, yt), (z1, yt), 'width = 15"', (0, 0.9))

    # depth (y) along the right, with the covers
    xr = z1+1.8
    for yy in (-y1, -y1+c, y1-c, y1):
        ax.plot([z1+0.3, xr+0.6], [yy, yy], 'k', lw=0.6)
    dim(ax, (xr, -y1), (xr, y1), 'depth = 24"', (0.9, 0), rot=90)
    dim(ax, (xr+2.2, y1-c), (xr+2.2, y1));   ax.text(xr+2.6, y1-c/2, 'cover = 1.5"', va='center', fontsize=8)
    dim(ax, (xr+2.2, -y1), (xr+2.2, -y1+c)); ax.text(xr+2.6, -y1+c/2, 'cover = 1.5"', va='center', fontsize=8)

    # covers along the bottom
    for zz in (-z1, -z1+c, z1-c, z1):
        ax.plot([zz, zz], [-y1-0.3, -y1-2.0], 'k', lw=0.6)
    dim(ax, (z1-c, -y1-1.6), (z1, -y1-1.6));   ax.text(z1-c/2, -y1-2.6, 'cover = 1.5"', ha='center', va='top', fontsize=8)
    dim(ax, (-z1, -y1-1.6), (-z1+c, -y1-1.6)); ax.text(-z1+c/2, -y1-2.6, 'cover = 1.5"', ha='center', va='top', fontsize=8)


def patch(ax, nfy, nfz, yI, zI, yJ, zJ, col):
    # same arguments as: patch rect $mat $nfY $nfZ $yI $zI $yJ $zJ
    dy, dz = (yJ-yI)/nfy, (zJ-zI)/nfz
    for i in range(nfy):
        for j in range(nfz):
            xa, ya = S(yI+i*dy, zI+j*dz)
            xb, yb = S(yI+(i+1)*dy, zI+(j+1)*dz)
            ax.add_patch(Rectangle((min(xa, xb), min(ya, yb)), abs(xb-xa), abs(yb-ya),
                                   facecolor=col, edgecolor='k', lw=0.6))


def draw_fibers(ax):
    # same patches as the script
    patch(ax, 10, 1, c-y1, c-z1, y1-c, z1-c, core)                             # core
    patch(ax, 10, 1, -y1, z1-c, y1, z1, cov); patch(ax, 10, 1, -y1, -z1, y1, c-z1, cov)        # left, right
    patch(ax, 2, 1, -y1, c-z1, c-y1, z1-c, cov); patch(ax, 2, 1, y1-c, c-z1, y1, z1-c, cov)    # bottom, top

    # bars (y, z): top, middle, bottom layers
    bars = [(y1-c, z) for z in (z1-c, 0, c-z1)] + [(0, z1-c), (0, c-z1)] + [(c-y1, z) for z in (z1-c, 0, c-z1)]
    for (yb, zb) in bars:
        x, y = S(yb, zb)
        ax.add_patch(Circle((x, y), 0.75, color='k', zorder=5))
        lab = f'({yb:g}, {zb:g})'
        if yb > 0:
            ax.text(x, y1+1.0, lab, ha='center', va='bottom', fontsize=8)
        elif yb < 0:
            ax.text(x, -y1-1.0, lab, ha='center', va='top', fontsize=8)
        else:
            ax.text(-8.0 if x < 0 else 8.0, 1.3, lab, ha='right' if x < 0 else 'left', va='bottom', fontsize=8)

    # axes
    ax.plot([0, 0], [-y1, y1], 'k:', lw=0.5, zorder=4); ax.plot([-z1, z1], [0, 0], 'k:', lw=0.5, zorder=4)
    arrow(ax, (0, 14.8), (0, 18.5)); ax.text(0.4, 18.5, 'y', va='top')
    arrow(ax, (-7.9, 0), (-13, 0)); ax.text(-13, 0.4, 'z', va='bottom')


fig, (axA, axB) = plt.subplots(1, 2, figsize=(10, 6.2))
draw_dimensions(axA)
draw_fibers(axB)
for ax, title in ((axA, '(a) Dimensions'), (axB, '(b) Fiber discretization')):
    ax.set_xlim(-14, 17); ax.set_ylim(-17, 19.5)
    ax.set_aspect('equal'); ax.axis('off')
    ax.text(0, -17, title, ha='center', va='bottom', fontsize=11)
fig.tight_layout()
fig.savefig(os.path.join(out, 'MomentCurvatureSection.png'), dpi=110, facecolor='white')
plt.close(fig)
