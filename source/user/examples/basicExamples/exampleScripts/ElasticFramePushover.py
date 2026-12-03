# OpenSees -- Open System for Earthquake Engineering Simulation
# Pacific Earthquake Engineering Research Center
# http://opensees.berkeley.edu/
#
# Basic Elastic Frame
# ----------------------
#  2d Force-Based Beam Column Elements with Elastic Sections
#  Gravity (Leaning) Column for PDelta Effects
#  Distributed Gravity Load & Displacement Controlled Pushover Analysis
#
# Example Objectives
# -----------------
#  Simple Introduction to OpenSees
#
# Units: kips, in, sec
# Written: fmk
# Date: January 2011 (Python version 2026)

import openseespy.opensees as ops

#
# set some parameters
#
ft = 12.0
Load1 = 1185.0
Load2 = 1185.0
Load3 = 970.0
numOrthogBays = 4  # bays in orthogonal direction, the frame is on the building perimeter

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

# Create nodes & add to Domain
#   command: node(nodeId, xCrd, yCrd)
ops.node(1, 0.0, 0.0)
ops.node(2, 360.0, 0.0)
ops.node(3, 720.0, 0.0)
ops.node(4, 1080.0, 0.0)
ops.node(5, 0.0, 162.0)
ops.node(6, 360.0, 162.0)
ops.node(7, 720.0, 162.0)
ops.node(8, 1080.0, 162.0)
ops.node(9, 0.0, 324.0)
ops.node(10, 360.0, 324.0)
ops.node(11, 720.0, 324.0)
ops.node(12, 1080.0, 324.0)
ops.node(13, 0.0, 486.0)
ops.node(14, 360.0, 486.0)
ops.node(15, 720.0, 486.0)
ops.node(16, 1080.0, 486.0)

# Set the boundary conditions - command: fix(nodeID, xRestrnt, yRestrnt, rZRestrnt)
ops.fix(1, 1, 1, 1)
ops.fix(2, 1, 1, 1)
ops.fix(3, 1, 1, 1)
ops.fix(4, 1, 1, 1)

# Define geometric transformations for beam-column elements
ops.geomTransf('Linear', 1)  # beams
ops.geomTransf('PDelta', 2)  # columns

# Define elastic sections - command: section('Elastic', secTag, E, A, Iz)
E = 29000.0
ops.section('Elastic', 1, E, 75.6, 3400.0)  # W14X257
ops.section('Elastic', 2, E, 91.4, 4330.0)  # W14X311
ops.section('Elastic', 3, E, 34.7, 5900.0)  # W33X118
ops.section('Elastic', 4, E, 34.2, 4930.0)  # W30X116
ops.section('Elastic', 5, E, 20.1, 1830.0)  # W24X68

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

# ---------------------------------
# Check Equilibrium
# ---------------------------------

# invoke command to determine nodal reactions
ops.reactions()

# nodeReaction command returns nodal reactions for specified node in a list
rxns = [ops.nodeReaction(nd) for nd in (1, 2, 3, 4, 17)]

inputedFy = -(frameFrac + gravFrac) * (Load1 + Load2 + Load3)  # loads added in negative Fy direction
computedFx = sum(r[0] for r in rxns)
computedFy = sum(r[1] for r in rxns)

print('\nEqilibrium Check After Gravity:')
print(f'SumX: Inputed: 0.0 + Computed: {computedFx} = {0.0 + computedFx}')
print(f'SumY: Inputed: {inputedFy} + Computed: {computedFy} = {inputedFy + computedFy}')

# ---------------------------------
# Lateral Load
# ---------------------------------

# set gravity loads constant and time in domain to 0.0
ops.loadConst('-time', 0.0)

ops.timeSeries('Linear', 2)
ops.pattern('Plain', 2, 2)
ops.load(13, 220.0, 0.0, 0.0)
ops.load(9, 180.0, 0.0, 0.0)
ops.load(5, 90.0, 0.0, 0.0)

# ---------------------------------
# Create Recorder
# ---------------------------------

ops.recorder('Element', '-file', 'EleForces.out', '-ele', 1, 4, 7, 10, 'forces')
ops.recorder('Node', '-file', 'RoofDisp.out', '-time', '-node', 16, '-dof', 1, 'disp')
ops.recorder('Node', '-file', 'BaseShear.out', '-time', '-node', 1, 2, 3, 4, 17, '-dof', 1, 'reaction')

# ---------------------------------
# Perform Pushover Analysis
# ---------------------------------

# change the integrator to displacement control, roof node 16 dof 1 in increments of dU
dU = 0.1
ops.integrator('DisplacementControl', 16, 1, dU)

# perform analysis steps until the roof drift reaches the target drift
H = 486.0           # building height
targetDrift = 2.0   # target roof drift in %
roofDrift = 0.0
ok = 0
while ok == 0 and roofDrift < targetDrift:
    ok = ops.analyze(1)
    roofDrift = ops.nodeDisp(16, 1) / H * 100.0

if ok != 0:
    print(f'\nPushover Analysis FAILED at roof drift {roofDrift:.4f} %')
else:
    print(f'\nPushover Analysis Completed: roof drift {roofDrift:.4f} %, load factor {ops.getLoadFactor(2):.4f}')

# ---------------------------------
# Check Equilibrium
# ---------------------------------

ops.reactions()

rxns = [ops.nodeReaction(nd) for nd in (1, 2, 3, 4, 17)]

inputedFx = ops.getLoadFactor(2) * (220.0 + 180.0 + 90.0)  # reference lateral loads times load factor
computedFx = sum(r[0] for r in rxns)
computedFy = sum(r[1] for r in rxns)

print('\nEqilibrium Check After Pushover:')
print(f'SumX: Inputed: {inputedFx} + Computed: {computedFx} = {inputedFx + computedFx}')
print(f'SumY: Inputed: {inputedFy} + Computed: {computedFy} = {inputedFy + computedFy}')

# print ele information for columns at base
ops.printModel('-ele', 1, 4, 7, 10)

ops.wipe()
