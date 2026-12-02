###########################################################
#                                                         #
# Static pushover of a single pile, modeled as a beam on  #
#  a nonlinear Winkler foundation.  Lateral soil response #
#  is described by p-y springs.  Vertical soil response   #
#  described by t-z and q-z springs.                      #
#                                                         #
#   Created by:  Chris McGann                             #
#                HyungSuk Shin                            #
#                Pedro Arduino                            #
#                Peter Mackenzie-Helnwein                 #
#              --University of Washington--               #
#                                                         #
#   Python version of staticBNWFpile.tcl                  #
#                                                         #
# ---> Basic units are kN and meters                      #
#                                                         #
###########################################################

import time
import openseespy.opensees as ops

from get_pyParam import get_pyParam
from get_tzParam import get_tzParam
from get_qzParam import get_qzParam
from elasticPileSection import elasticPileSection

ops.wipe()

#----------------------------------------------------------
#  pile geometry and mesh
#----------------------------------------------------------

# length of pile head (above ground surface) (m)
L1 = 1.0
# length of embedded pile (below ground surface) (m)
L2 = 20.0
# pile diameter
diameter = 1.0

# number of pile elements
nElePile = 84
# pile element length
eleSize = (L1 + L2) / nElePile

# number of total pile nodes
nNodePile = 1 + nElePile

#----------------------------------------------------------
#  create spring nodes
#----------------------------------------------------------

# spring nodes created with 3 dim, 3 dof
ops.model('BasicBuilder', '-ndm', 3, '-ndf', 3)

# counter to determine number of embedded nodes
count = 0

# create spring nodes
for i in range(1, nNodePile + 1):
    # z-coordinates of nodes depend on element length
    zCoord = eleSize * (i - 1)
    # only create spring nodes over embedded length of pile
    if zCoord <= L2:
        ops.node(i, 0.00, 0.00, zCoord)
        ops.node(i + 100, 0.00, 0.00, zCoord)
        count += 1
print('Finished creating all spring nodes...')

# number of embedded nodes
nNodeEmbed = count

# spring node fixities
for i in range(1, nNodeEmbed + 1):
    ops.fix(i, 1, 1, 1)
    ops.fix(i + 100, 0, 1, 1)
print('Finished creating all spring node fixities...')

#----------------------------------------------------------
#  soil properties
#----------------------------------------------------------

# soil unit weight (kN/m^3)
gamma = 17.0
# soil internal friction angle (degrees)
phi = 36.0
# soil shear modulus at pile tip (kPa)
Gsoil = 150000

# select pult definition method for p-y curves
# API (default) --> 1
# Brinch Hansen --> 2
puSwitch = 1

# variation in coefficent of subgrade reaction with depth for p-y curves
# API linear variation (default)   --> 1
# modified API parabolic variation --> 2
kSwitch = 1

# effect of ground water on subgrade reaction modulus for p-y curves
# above gwt --> 1
# below gwt --> 2
gwtSwitch = 1

#----------------------------------------------------------
#  create spring material objects
#----------------------------------------------------------

# p-y spring material
for i in range(1, nNodeEmbed + 1):
    # depth of current py node
    pyDepth = L2 - eleSize * (i - 1)
    # procedure to define pult and y50
    pult, y50 = get_pyParam(pyDepth, gamma, phi, diameter, eleSize, puSwitch, kSwitch, gwtSwitch)
    ops.uniaxialMaterial('PySimple1', i, 2, pult, y50, 0.0)

# t-z spring material
for i in range(2, nNodeEmbed + 1):
    # depth of current tz node
    pyDepth = eleSize * (i - 1)
    # vertical effective stress at current depth
    sigV = gamma * pyDepth
    # procedure to define tult and z50
    tult, z50 = get_tzParam(phi, diameter, sigV, eleSize)
    ops.uniaxialMaterial('TzSimple1', i + 100, 2, tult, z50, 0.0)

# q-z spring material
# vertical effective stress at pile tip, no water table (depth is embedded pile length)
sigVq = gamma * L2
# procedure to define qult and z50
qult, z50q = get_qzParam(phi, diameter, sigVq, Gsoil)
ops.uniaxialMaterial('QzSimple1', 101, 2, qult, z50q, 0.0, 0.0)

print('Finished creating all p-y, t-z, and z-z spring material objects...')

#----------------------------------------------------------
#  create zero-length elements for springs
#----------------------------------------------------------

# element at the pile tip (has q-z spring)
ops.element('zeroLength', 1001, 1, 101, '-mat', 1, 101, '-dir', 1, 3)

# remaining elements
for i in range(2, nNodeEmbed + 1):
    ops.element('zeroLength', i + 1000, i, i + 100, '-mat', i, i + 100, '-dir', 1, 3)
print('Finished creating all zero-Length elements for springs...')

#----------------------------------------------------------
#  create pile nodes
#----------------------------------------------------------

# pile nodes created with 3 dimensions, 6 degrees of freedom
ops.model('BasicBuilder', '-ndm', 3, '-ndf', 6)

# create pile nodes
for i in range(1, nNodePile + 1):
    # z-coordinates of nodes depend on element length
    zCoord = eleSize * (i - 1)
    ops.node(i + 200, 0.00, 0.00, zCoord)
print('Finished creating all pile nodes...')

# create coordinate-transformation object
ops.geomTransf('Linear', 1, 0.0, -1.0, 0.0)

# create fixity at pile head (location of loading)
ops.fix(200 + nNodePile, 0, 1, 0, 1, 0, 1)

# create fixities for remaining pile nodes
for i in range(202, 200 + nNodePile):
    ops.fix(i, 0, 1, 0, 1, 0, 1)
print('Finished creating all pile node fixities...')

#----------------------------------------------------------
#  define equal dof between pile and spring nodes
#----------------------------------------------------------

for i in range(1, nNodeEmbed + 1):
    ops.equalDOF(i + 200, i + 100, 1, 3)
print('Finished creating all equal degrees of freedom...')

#----------------------------------------------------------
#  pile section
#----------------------------------------------------------

# elastic pile section
secTag3D = elasticPileSection()

#----------------------------------------------------------
#  create pile elements
#----------------------------------------------------------

# Gauss-Legendre integration with 3 integration points along each element
ops.beamIntegration('Legendre', 1, secTag3D, 3)

for i in range(201, 200 + nElePile + 1):
    ops.element('dispBeamColumn', i, i, i + 1, 1, 1)
print('Finished creating all pile elements...')

#----------------------------------------------------------
#  create recorders
#----------------------------------------------------------

# record information at specified increments
timeStep = 0.5

# record displacements at pile nodes
ops.recorder('Node', '-file', 'pileDisp.out', '-time', '-nodeRange', 201, 200 + nNodePile,
             '-dof', 1, 2, 3, '-dT', timeStep, 'disp')
# record reaction force in the p-y springs
ops.recorder('Node', '-file', 'reaction.out', '-time', '-nodeRange', 1, nNodePile,
             '-dof', 1, '-dT', timeStep, 'reaction')
# record element forces in pile elements
ops.recorder('Element', '-file', 'pileForce.out', '-time', '-eleRange', 201, 200 + nElePile,
             '-dT', timeStep, 'globalForce')
print('Finished creating all recorders...')

#----------------------------------------------------------
#  create the loading
#----------------------------------------------------------

ops.setTime(10.0)

# path time series: load factor 0 until t=10, ramps to 1 at t=20, then held constant
ops.timeSeries('Path', 1, '-time', 0, 10, 20, 10000, '-values', 0, 0, 1, 1, '-factor', 1)

# apply point load at the uppermost pile node in the x-direction
ops.pattern('Plain', 10, 1)
ops.load(200 + nNodePile, 3500, 0.0, 0.0, 0.0, 0.0, 0.0)
print('Finished creating loading object...')

#----------------------------------------------------------
#  create the analysis
#----------------------------------------------------------

ops.integrator('LoadControl', 0.05)
ops.numberer('RCM')
ops.system('SparseGeneral')
ops.constraints('Transformation')
ops.test('NormDispIncr', 1e-5, 20, 1)
ops.algorithm('Newton')
ops.analysis('Static')

startT = time.time()
print('Starting Load Application...')
ops.analyze(201)

endT = time.time()
print('Load Application finished...')
print(f'Loading Analysis execution time: {endT - startT:.0f} seconds.')

ops.wipe()
