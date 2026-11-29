# OpenSees -- Open System for Earthquake Engineering Simulation
# Pacific Earthquake Engineering Research Center
# http://opensees.berkeley.edu/
#
# Basic Elastic Frame
# ----------------------
#  2d Elastic Beam Column Elements
#  Distributed Load & Pushover Analysis
#
# Example Objectives
# -----------------
#  Simple Introduction to OpenSees
#
# Units: kips, in, sec
# Written: fmk
# Date: January 2011 (Python version 2026)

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

# set floor masses
m1 = Load1 / (4 * g)  # 4 nodes per floor
m2 = Load2 / (4 * g)
m3 = Load3 / (4 * g)

# set floor distributed loads
w1 = Load1 / (90 * ft)  # frame 90 ft long
w2 = Load2 / (90 * ft)
w3 = Load3 / (90 * ft)

# ------------------------------
# Start of model generation
# ------------------------------

# Remove existing model
ops.wipe()

# Create ModelBuilder (with two-dimensions and 3 DOF/node)
ops.model('BasicBuilder', '-ndm', 2, '-ndf', 3)

# Create nodes & add to Domain
#   command: node(nodeId, xCrd, yCrd, '-mass', massX, massY, massRz)
#   NOTE: mass is optional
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

# Define elements
# Create elastic beam-column elements
#   command: element('elasticBeamColumn', eleID, node1, node2, A, E, Iz, geomTransfTag)

# Define the Columns
ops.element('elasticBeamColumn', 1, 1, 5, 75.6, 29000.0, 3400.0, 2)    # W14X257
ops.element('elasticBeamColumn', 2, 5, 9, 75.6, 29000.0, 3400.0, 2)    # W14X257
ops.element('elasticBeamColumn', 3, 9, 13, 75.6, 29000.0, 3400.0, 2)   # W14X257
ops.element('elasticBeamColumn', 4, 2, 6, 91.4, 29000.0, 4330.0, 2)    # W14X311
ops.element('elasticBeamColumn', 5, 6, 10, 91.4, 29000.0, 4330.0, 2)   # W14X311
ops.element('elasticBeamColumn', 6, 10, 14, 91.4, 29000.0, 4330.0, 2)  # W14X311
ops.element('elasticBeamColumn', 7, 3, 7, 91.4, 29000.0, 4330.0, 2)    # W14X311
ops.element('elasticBeamColumn', 8, 7, 11, 91.4, 29000.0, 4330.0, 2)   # W14X311
ops.element('elasticBeamColumn', 9, 11, 15, 91.4, 29000.0, 4330.0, 2)  # W14X311
ops.element('elasticBeamColumn', 10, 4, 8, 75.6, 29000.0, 3400.0, 2)   # W14X257
ops.element('elasticBeamColumn', 11, 8, 12, 75.6, 29000.0, 3400.0, 2)  # W14X257
ops.element('elasticBeamColumn', 12, 12, 16, 75.6, 29000.0, 3400.0, 2) # W14X257

# Define the Beams
ops.element('elasticBeamColumn', 13, 5, 6, 34.7, 29000.0, 5900.0, 1)   # W33X118
ops.element('elasticBeamColumn', 14, 6, 7, 34.7, 29000.0, 5900.0, 1)   # W33X118
ops.element('elasticBeamColumn', 15, 7, 8, 34.7, 29000.0, 5900.0, 1)   # W33X118
ops.element('elasticBeamColumn', 16, 9, 10, 34.2, 29000.0, 4930.0, 1)  # W30X116
ops.element('elasticBeamColumn', 17, 10, 11, 34.2, 29000.0, 4930.0, 1) # W30X116
ops.element('elasticBeamColumn', 18, 11, 12, 34.2, 29000.0, 4930.0, 1) # W30X116
ops.element('elasticBeamColumn', 19, 13, 14, 20.1, 29000.0, 1830.0, 1) # W24X68
ops.element('elasticBeamColumn', 20, 14, 15, 20.1, 29000.0, 1830.0, 1) # W24X68
ops.element('elasticBeamColumn', 21, 15, 16, 20.1, 29000.0, 1830.0, 1) # W24X68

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
rxns = [ops.nodeReaction(nd) for nd in (1, 2, 3, 4)]

inputedFy = -Load1 - Load2 - Load3  # loads added in negative Fy direction to ele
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

# ---------------------------------
# Perform Lateral Analysis
# ---------------------------------

ops.analyze(1)

# ---------------------------------
# Check Equilibrium
# ---------------------------------

ops.reactions()

rxns = [ops.nodeReaction(nd) for nd in (1, 2, 3, 4)]

inputedFx = 220.0 + 180.0 + 90.0
computedFx = sum(r[0] for r in rxns)
computedFy = sum(r[1] for r in rxns)

print('\nEqilibrium Check After Lateral Loads:')
print(f'SumX: Inputed: {inputedFx} + Computed: {computedFx} = {inputedFx + computedFx}')
print(f'SumY: Inputed: {inputedFy} + Computed: {computedFy} = {inputedFy + computedFy}')

# print ele information for columns at base
ops.printModel('-ele', 1, 4, 7, 10)

# ---------------------------------
# Check Eigenvalues
# ---------------------------------

eigenValues = ops.eigen(5)

print('\nEigenvalues:')
for i, eigenValue in enumerate(eigenValues):
    print(f'T{i+1} = {2*PI/math.sqrt(eigenValue)}')

# create a recorder to record the eigenvectors at all free nodes (one line per mode)
ops.recorder('Node', '-file', 'eigenvector.out', '-nodeRange', 5, 16, '-dof', 1, 2, 3, 'eigen')

# record the results into the file
ops.record()

ops.wipe()
