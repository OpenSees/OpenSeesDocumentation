# OpenSees -- Open System for Earthquake Engineering Simulation
# Pacific Earthquake Engineering Research Center
#
# Basic Truss Example
#  2d linear-elastic three bar truss subject to static loads

import openseespy.opensees as ops

# units: kip, in

# Remove existing model
ops.wipe()

# Create ModelBuilder (with two-dimensions and 2 DOF/node)
ops.model('BasicBuilder', '-ndm', 2, '-ndf', 2)

# Create nodes
# ------------
# Create nodes & add to Domain - command: node(nodeId, xCrd, yCrd)
ops.node(1, 0.0, 0.0)
ops.node(2, 144.0, 0.0)
ops.node(3, 168.0, 0.0)
ops.node(4, 72.0, 96.0)

# Set the boundary conditions - command: fix(nodeID, xRestrnt, yRestrnt)
ops.fix(1, 1, 1)
ops.fix(2, 1, 1)
ops.fix(3, 1, 1)

# Define materials for truss elements
# -----------------------------------
# Create Elastic material prototype - command: uniaxialMaterial('Elastic', matID, E)
ops.uniaxialMaterial('Elastic', 1, 3000)

#
# Define elements
#

# Create truss elements - command: element('Truss', trussID, node1, node2, A, matID)
ops.element('Truss', 1, 1, 4, 10.0, 1)
ops.element('Truss', 2, 2, 4, 5.0, 1)
ops.element('Truss', 3, 3, 4, 5.0, 1)

# Define loads
# ------------
#

# create a Linear TimeSeries with a tag of 1
ops.timeSeries('Linear', 1)

# Create a Plain load pattern associated with the TimeSeries,
# command: pattern('Plain', patternTag, timeSeriesTag)
ops.pattern('Plain', 1, 1)

# Create the nodal load - command: load(nodeID, xForce, yForce)
ops.load(4, 100, -50)

# Create the system of equation
ops.system('BandSPD')

# Create the DOF numberer, the reverse Cuthill-McKee algorithm
ops.numberer('RCM')

# Create the constraint handler, a Plain handler is used as homo constraints
ops.constraints('Plain')

# Create the integration scheme, the LoadControl scheme using steps of 1.0
ops.integrator('LoadControl', 1.0)

# Create the solution algorithm, a Linear algorithm is created
ops.algorithm('Linear')

# create the analysis object
ops.analysis('Static')

# create a Recorder object for the nodal displacements at node 4
ops.recorder('Node', '-file', 'example.out', '-time', '-node', 4, '-dof', 1, 2, 'disp')

# create a Recorder for element forces, one for global system and the other for local system
ops.recorder('Element', '-file', 'eleGlobal.out', '-time', '-ele', 1, 2, 3, 'forces')
ops.recorder('Element', '-file', 'eleLocal.out', '-time', '-ele', 1, 2, 3, 'basicForces')

ops.analyze(1)

print(f'node 4 displacement: {ops.nodeDisp(4)}')
ops.printModel('node', 4)
ops.printModel('ele')

ops.wipe()
