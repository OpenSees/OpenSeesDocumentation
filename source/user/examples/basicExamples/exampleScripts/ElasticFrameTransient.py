# OpenSees -- Open System for Earthquake Engineering Simulation
# Pacific Earthquake Engineering Research Center
#
# Basic Elastic Frame
# ----------------------
#  2d Force-Based Beam Column Elements with Fiber Sections of an Elastic Material
#  Gravity (Leaning) Column for PDelta Effects
#  Dynamic Analysis given elCentro data using UniformExcitation

# Units: kips, in, sec

import math
import openseespy.opensees as ops

#
# set some parameters
#

PI = 2.0 * math.asin(1.0)
g = 386.4
ft = 12.0
Load1 = 1185.0
Load2 = 1185.0
Load3 = 970.0
numOrthogBays = 4   # bays in orthogonal direction, the frame is on the building perimeter
record = 'IELC180'  # ElCentro Motion
zeta = 0.02         # 2% damping
modeI = 1           # first mode damping pinned to (mode 1)
modeJ = 3           # second mode damping pinned to (mode 3)

# set floor masses: frame is 1 of 2 lateral frames so carries half the floor mass
m1 = 0.5 * Load1 / (4 * g)  # 4 nodes per floor
m2 = 0.5 * Load2 / (4 * g)
m3 = 0.5 * Load3 / (4 * g)

# set distributed loads on frame beams: perimeter frame carries half an orthogonal bay
frameFrac = 1.0 / (2 * numOrthogBays)
w1 = frameFrac * Load1 / (90 * ft)  # frame 90 ft long
w2 = frameFrac * Load2 / (90 * ft)
w3 = frameFrac * Load3 / (90 * ft)

# set gravity column loads: frame is 1 of 2 lateral frames so is responsible for half the
# floor load for PDelta, the part not on the frame beams goes on the gravity column (3/8 for 4 bays)
gravFrac = 0.5 - frameFrac
P1 = gravFrac * Load1
P2 = gravFrac * Load2
P3 = gravFrac * Load3

# ------------------------------
# Start of model generation
# ------------------------------

# Remove existing model
ops.wipe()

# Create ModelBuilder (with two-dimensions and 3 DOF/node)
ops.model('BasicBuilder', '-ndm', 2, '-ndf', 3)

# Create nodes & add to Domain - command: node(nodeId, xCrd, yCrd, '-mass', massX, massY, massRz)
# NOTE: mass is optional
ops.node(1, 0.0, 0.0)
ops.node(2, 360.0, 0.0)
ops.node(3, 720.0, 0.0)
ops.node(4, 1080.0, 0.0)
ops.node(5, 0.0, 162.0, '-mass', m1, m1, 0.0)
ops.node(6, 360.0, 162.0, '-mass', m1, m1, 0.0)
ops.node(7, 720.0, 162.0, '-mass', m1, m1, 0.0)
ops.node(8, 1080.0, 162.0, '-mass', m1, m1, 0.0)
ops.node(9, 0.0, 324.0, '-mass', m2, m2, 0.0)
ops.node(10, 360.0, 324.0, '-mass', m2, m2, 0.0)
ops.node(11, 720.0, 324.0, '-mass', m2, m2, 0.0)
ops.node(12, 1080.0, 324.0, '-mass', m2, m2, 0.0)
ops.node(13, 0.0, 486.0, '-mass', m3, m3, 0.0)
ops.node(14, 360.0, 486.0, '-mass', m3, m3, 0.0)
ops.node(15, 720.0, 486.0, '-mass', m3, m3, 0.0)
ops.node(16, 1080.0, 486.0, '-mass', m3, m3, 0.0)

# Set the boundary conditions - command: fix(nodeID, xRestrnt, yRestrnt, rZRestrnt)
ops.fix(1, 1, 1, 1)
ops.fix(2, 1, 1, 1)
ops.fix(3, 1, 1, 1)
ops.fix(4, 1, 1, 1)

# Define geometric transformations for beam-column elements
ops.geomTransf('Linear', 1)  # beams
ops.geomTransf('PDelta', 2)  # columns

# Define the material - command: uniaxialMaterial('Elastic', matTag, E)
E = 29000.0
ops.uniaxialMaterial('Elastic', 1, E)


# Define a function to create a fiber section for a wide flange (W) shape:
#   the flanges are created with patch rect commands, nff fibers through the thickness
#   the web is created with nfw individual fiber commands
#   the local y axis is in the direction of the depth d, z in the direction of the width bf
#   in 2d there is only bending about the z-z axis, so the z location of a fiber does not
#   matter and fibers are only needed at z = 0: one fiber across the width of each flange
def WSection2D(secTag, matTag, d, bf, tf, tw, nff, nfw):
    y1 = d / 2.0       # y of the outside of the flanges
    y2 = y1 - tf       # y of the inside of the flanges
    z1 = bf / 2.0
    hw = d - 2.0 * tf  # height of the web
    Aw = hw * tw / nfw  # area of each web fiber
    ops.section('Fiber', secTag)
    # flanges - command: patch('rect', matTag, numSubdivY, numSubdivZ, yI, zI, yJ, zJ)
    ops.patch('rect', matTag, nff, 1, y2, -z1, y1, z1)
    ops.patch('rect', matTag, nff, 1, -y1, -z1, -y2, z1)
    # web - command: fiber(yLoc, zLoc, area, matTag)
    for i in range(nfw):
        y = -y2 + (i + 0.5) * hw / nfw
        ops.fiber(y, 0.0, Aw, matTag)


# Define the fiber sections - command: WSection2D(secTag, matTag, d, bf, tf, tw, nff, nfw)
WSection2D(1, 1, 16.4, 16.0, 1.89, 1.18, 4, 8)     # W14X257
WSection2D(2, 1, 17.1, 16.2, 2.26, 1.41, 4, 8)     # W14X311
WSection2D(3, 1, 32.9, 11.5, 0.740, 0.550, 4, 8)   # W33X118
WSection2D(4, 1, 30.0, 10.5, 0.850, 0.565, 4, 8)   # W30X116
WSection2D(5, 1, 23.7, 8.97, 0.585, 0.415, 4, 8)   # W24X68

# Define beam integrations - command: beamIntegration('Lobatto', tag, secTag, numIntgrPts)
np = 5
ops.beamIntegration('Lobatto', 1, 1, np)  # W14X257
ops.beamIntegration('Lobatto', 2, 2, np)  # W14X311
ops.beamIntegration('Lobatto', 3, 3, np)  # W33X118
ops.beamIntegration('Lobatto', 4, 4, np)  # W30X116
ops.beamIntegration('Lobatto', 5, 5, np)  # W24X68

# Define elements
# Create force-based beam-column elements
#   command: element('forceBeamColumn', eleID, node1, node2, geomTransfTag, integrationTag)

# Define the Columns
ops.element('forceBeamColumn', 1, 1, 5, 2, 1)     # W14X257
ops.element('forceBeamColumn', 2, 5, 9, 2, 1)     # W14X257
ops.element('forceBeamColumn', 3, 9, 13, 2, 1)    # W14X257
ops.element('forceBeamColumn', 4, 2, 6, 2, 2)     # W14X311
ops.element('forceBeamColumn', 5, 6, 10, 2, 2)    # W14X311
ops.element('forceBeamColumn', 6, 10, 14, 2, 2)   # W14X311
ops.element('forceBeamColumn', 7, 3, 7, 2, 2)     # W14X311
ops.element('forceBeamColumn', 8, 7, 11, 2, 2)    # W14X311
ops.element('forceBeamColumn', 9, 11, 15, 2, 2)   # W14X311
ops.element('forceBeamColumn', 10, 4, 8, 2, 1)    # W14X257
ops.element('forceBeamColumn', 11, 8, 12, 2, 1)   # W14X257
ops.element('forceBeamColumn', 12, 12, 16, 2, 1)  # W14X257

# Define the Beams
ops.element('forceBeamColumn', 13, 5, 6, 1, 3)    # W33X118
ops.element('forceBeamColumn', 14, 6, 7, 1, 3)    # W33X118
ops.element('forceBeamColumn', 15, 7, 8, 1, 3)    # W33X118
ops.element('forceBeamColumn', 16, 9, 10, 1, 4)   # W30X116
ops.element('forceBeamColumn', 17, 10, 11, 1, 4)  # W30X116
ops.element('forceBeamColumn', 18, 11, 12, 1, 4)  # W30X116
ops.element('forceBeamColumn', 19, 13, 14, 1, 5)  # W24X68
ops.element('forceBeamColumn', 20, 14, 15, 1, 5)  # W24X68
ops.element('forceBeamColumn', 21, 15, 16, 1, 5)  # W24X68

# Define the gravity column
#   elastic columns with moment releases at both ends ('-release', 3) and the PDelta
#   transformation of the frame columns, axial stiffness 3 times a W14X311 column

# gravity column nodes, placed one bay to the right of the frame
ops.node(17, 1440.0, 0.0)
ops.node(18, 1440.0, 162.0)
ops.node(19, 1440.0, 324.0)
ops.node(20, 1440.0, 486.0)

# fix the base; with moments released there is no rotational stiffness at the other
# gravity column nodes, so fix their rotation
ops.fix(17, 1, 1, 1)
ops.fix(18, 0, 0, 1)
ops.fix(19, 0, 0, 1)
ops.fix(20, 0, 0, 1)

# create the elements
#   command: element('elasticBeamColumn', eleID, node1, node2, A, E, Iz, geomTransfTag, '-release', relCode)
Agc = 3 * 91.4
Igc = 3 * 4330.0
ops.element('elasticBeamColumn', 22, 17, 18, Agc, E, Igc, 2, '-release', 3)
ops.element('elasticBeamColumn', 23, 18, 19, Agc, E, Igc, 2, '-release', 3)
ops.element('elasticBeamColumn', 24, 19, 20, Agc, E, Igc, 2, '-release', 3)

# tie gravity column to the frame - command: equalDOF(retainedNode, constrainedNode, dof)
ops.equalDOF(8, 18, 1)
ops.equalDOF(12, 19, 1)
ops.equalDOF(16, 20, 1)

# Define loads for Gravity Analysis
# ---------------------------------

# Create a Linear TimeSeries (load factor varies linearly with time)
#   command: timeSeries('Linear', tag)
ops.timeSeries('Linear', 1)

# Create a Plain load pattern with the Linear TimeSeries
#   command: pattern('Plain', tag, timeSeriesTag)
ops.pattern('Plain', 1, 1)
ops.eleLoad('-ele', 13, 14, 15, '-type', '-beamUniform', -w1)
ops.eleLoad('-ele', 16, 17, 18, '-type', '-beamUniform', -w2)
ops.eleLoad('-ele', 19, 20, 21, '-type', '-beamUniform', -w3)
ops.load(18, 0.0, -P1, 0.0)
ops.load(19, 0.0, -P2, 0.0)
ops.load(20, 0.0, -P3, 0.0)

# ---------------------------------
# Create Analysis for Gravity Loads
# ---------------------------------

# Create the system of equation, a SPD using a band storage scheme
ops.system('BandSPD')

# Create the DOF numberer, the reverse Cuthill-McKee algorithm
ops.numberer('RCM')

# Create the constraint handler, a Plain handler is used as homo constraints
ops.constraints('Plain')

# Create the integration scheme, the LoadControl scheme using steps of 1.0
ops.integrator('LoadControl', 1.0)

# Create the convergence test and the solution algorithm, a Newton algorithm
ops.test('NormDispIncr', 1.0e-10, 6)
ops.algorithm('Newton')

# create the analysis object
ops.analysis('Static')

# ---------------------------------
# Perform Gravity Analysis
# ---------------------------------

ops.analyze(1)

# ----------------------------------------------------
# set gravity loads constant and time in domain to 0.0
# ----------------------------------------------------

ops.loadConst('-time', 0.0)

# ----------------------------------
# Determine Rayleigh Damping Factors
# ----------------------------------

eigenValues = ops.eigen(5)
wI = math.sqrt(eigenValues[modeI - 1])
wJ = math.sqrt(eigenValues[modeJ - 1])
alphaM = zeta * 2.0 * wI * wJ / (wI + wJ)
betaK = zeta * 2.0 / (wI + wJ)
ops.rayleigh(alphaM, 0.0, 0.0, betaK)

print('\nEigenvalues:')
for i, eigenValue in enumerate(eigenValues):
    print(f'T{i+1} = {2*PI/math.sqrt(eigenValue)}')

#
# Define Dynamic Loads - Uniform Excitation
#

def ReadRecord(inFilename, outFilename):
    """Read a PEER strong motion record (old SMD or new NGA format), write the
    acceleration values to outFilename, and return (dt, nPts)."""
    dt = 0.0
    nPts = 0
    with open(inFilename, 'r') as inFile, open(outFilename, 'w') as outFile:
        inHeader = True
        for line in inFile:
            words = line.replace(',', ' ').split()
            if len(words) == 0:
                continue
            if not inHeader:
                outFile.write(line)
            elif words[0] == 'NPTS=':
                # old SMD format: NPTS=  4000, DT= .01000 SEC
                nPts = int(words[1])
                dt = float(words[words.index('DT=') + 1])
                inHeader = False
            elif words[-1] == 'DT' and len(words) >= 4:
                # new NGA format: 3930 0.00500 NPTS, DT
                nPts = int(words[0])
                dt = float(words[1])
                inHeader = False
    return dt, nPts


dT, nPts = ReadRecord(record + '.AT2', record + '.acc')

# the record is in units of g, so it is scaled by g to get in/sec^2
ops.timeSeries('Path', 2, '-filePath', record + '.acc', '-dt', dT, '-factor', g)
ops.pattern('UniformExcitation', 2, 1, '-accel', 2)

#
# create a recorder
#

ops.recorder('Node', '-time', '-file', 'disp.out', '-node', 13, 9, 5, 1, '-dof', 1, 2, 3, 'disp')
ops.recorder('Node', '-time', '-file', 'relAccel.out', '-node', 13, 9, 5, 1, '-dof', 1, 'accel')
ops.recorder('Node', '-time', '-file', 'totalAccel.out', '-timeSeries', 2, '-node', 13, 9, 5, 1, '-dof', 1, 'accel')

#
# Create the transient Analysis
#

# wipeAnalysis first as moving from static to transient
ops.wipeAnalysis()

ops.system('BandGeneral')
ops.constraints('Plain')
ops.test('NormUnbalance', 1.0e-6, 10)
ops.algorithm('Newton')
ops.numberer('RCM')
ops.integrator('Newmark', 0.5, 0.25)  # Newmark average acceleration
ops.analysis('Transient')

#
# Perform the Transient Analysis
#

# analyze one step at a time, keeping track of the peak roof displacement
maxDisp = 0.0
tMax = 0.0
for i in range(nPts):
    if ops.analyze(1, dT) != 0:
        print(f'analysis failed at time {ops.getTime()}')
        break
    u = abs(ops.nodeDisp(13, 1))
    if u > maxDisp:
        maxDisp = u
        tMax = ops.getTime()

print(f'\nPeak roof displacement: {maxDisp} at time {tMax}')

ops.wipe()
