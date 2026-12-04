###########################################################
#                                                         #
# 3D site response analysis of a soil deposit on an       #
# elastic half-space.  Shaking is applied in a single     #
# plane, and the site has a slope out of the plane of     #
# shaking.  The finite rigidity of the underlying medium  #
# is considered through the use of a viscous damper at    #
# the base of the soil column.                            #
#                                                         #
#   Created by:  Chris McGann                             #
#                Pedro Arduino                            #
#              --University of Washington--               #
#                                                         #
#   Python version of freeField3D.tcl                     #
#                                                         #
# ---> Basic units are kN and m   (unless specified)      #
#                                                         #
###########################################################

import math
import time
import openseespy.opensees as ops

ops.wipe()

#-----------------------------------------------------------------------------------------
#  1. INPUT: CHANGE THESE TO MODEL A DIFFERENT SITE
#-----------------------------------------------------------------------------------------

# grade of slope (%), the slope is in the z direction (shaking is in the x direction)
grade = 2.0

# layer thicknesses (m), listed from the base of the column up:
#   layer 1 = dense sand, layer 2 = saturated loose sand, layer 3 = moist loose sand.
# The water table is at the bottom of layer 3, i.e. layer 3 is the crust above the water table.
layerThick = [20.0, 8.0, 2.0]

# target element height (m); each layer is divided into equal elements close to this size
eleSize = 0.5

# plan dimensions of the soil column (m), in x and in z
colWidth = 2.0

# input motion: velocity time history file, its time step (s) and number of points
velocityFile = 'yerbaNSvelocity.out'
motionDT = 0.005
motionSteps = 7990

#-----------------------------------------------------------------------------------------
#  2. MESH GEOMETRY
#-----------------------------------------------------------------------------------------

# The column is a stack of 8-node bricks. Starting at the base, step up through the layers,
# recording the elevation (y) of every level of nodes and the layer of each element.
levelY = [0.0]
eleLayer = []
yBase = 0.0
for layer, thick in enumerate(layerThick, start=1):
    nEle = max(1, int(thick / eleSize + 0.5))
    dy = thick / nEle
    for k in range(1, nEle + 1):
        levelY.append(yBase + k * dy)
        eleLayer.append(layer)
    yBase += thick
soilThick = yBase
waterTable = layerThick[-1]
numLayers = len(layerThick)
nElemT = len(eleLayer)
nLevels = len(levelY)
nNodeT = 4 * nLevels
print(f'soil thickness: {soilThick} m, {nElemT} elements, {nNodeT} soil nodes')

#-----------------------------------------------------------------------------------------
#  3. NODES, FIXITIES AND PERIODIC BOUNDARY CONDITIONS
#-----------------------------------------------------------------------------------------

# Every node has 4 DOF: ux, uy, uz and the pore pressure p. Each level has four nodes,
# numbered 4L-3 to 4L for level L, at the corners (0,0), (0,W), (W,W) and (W,0) in (x,z).
ops.model('BasicBuilder', '-ndm', 3, '-ndf', 4)

for L in range(1, nLevels + 1):
    y = levelY[L - 1]
    n = 4 * L - 3
    for nodeTag, x, z in ((n, 0.0, 0.0), (n + 1, 0.0, colWidth),
                          (n + 2, colWidth, colWidth), (n + 3, colWidth, 0.0)):
        ops.node(nodeTag, x, y, z)

        # pore pressure is zero (drained) above the water table
        if y >= soilThick - waterTable - 1.0e-6:
            ops.fix(nodeTag, 0, 0, 0, 1)

# base of the column: fixed vertically and in z, free to move in x (the dashpot direction)
for i in range(1, 5):
    ops.fix(i, 0, 1, 1, 0)
ops.equalDOF(1, 2, 1)
ops.equalDOF(1, 3, 1)
ops.equalDOF(1, 4, 1)

# periodic boundary: the four nodes of every other level move together
for L in range(2, nLevels + 1):
    n = 4 * L - 3
    ops.equalDOF(n, n + 1, 1, 2, 3)
    ops.equalDOF(n, n + 2, 1, 2, 3)
    ops.equalDOF(n, n + 3, 1, 2, 3)
print('Finished creating nodes and boundary conditions...')

#-----------------------------------------------------------------------------------------
#  4. SOIL MATERIALS
#-----------------------------------------------------------------------------------------

# body force accelerations: gravity has components in y and, because of the slope, in z
g = -9.81
slope = math.atan(grade / 100.0)
xWgt = 0.0
yWgt = g * math.cos(slope)
zWgt = g * math.sin(slope)

# layer 1: dense sand
ops.nDMaterial('PressureDependMultiYield02', 1, 3, 2.45, 1.3e5, 2.6e5, 39, 0.1,
               101.0, 0.5, 26, 0.010, 0.0, 0.35,
               0.0, 20, 5.0, 3.0, 1.0,
               0.0, 0.47, 0.9, 0.02, 0.7, 101.0)
# layer 2: saturated loose sand
ops.nDMaterial('PressureDependMultiYield02', 2, 3, 2.24, 9.0e4, 2.2e5, 32, 0.1,
               101.0, 0.5, 26, 0.067, 0.23, 0.06,
               0.27, 20, 5.0, 3.0, 1.0,
               0.0, 0.77, 0.9, 0.02, 0.7, 101.0)
# layer 3: moist loose sand
ops.nDMaterial('PressureDependMultiYield02', 3, 3, 1.8, 9.0e4, 2.2e5, 32, 0.1,
               101.0, 0.5, 26, 0.067, 0.23, 0.06,
               0.27, 20, 5.0, 3.0, 1.0,
               0.0, 0.77, 0.9, 0.02, 0.7, 101.0)

# fluid bulk modulus (kPa), permeability (m/s) and void ratio of each layer
uBulk = [2.2e6, 2.2e6, 2.2e6]
perm = [1.0e-2, 1.0e-5, 1.0e-2]
eVoid = [0.47, 0.77, 0.77]

#-----------------------------------------------------------------------------------------
#  5. SOIL ELEMENTS
#-----------------------------------------------------------------------------------------

# Element j connects the four nodes of level j (bottom face) to the four of level j+1 (top).
alpha = 1.5e-6
for j in range(1, nElemT + 1):
    layer = eleLayer[j - 1]
    n1 = 4 * j - 3
    nodes = [n1 + i for i in range(8)]

    # permeabilities are set to 1.0 m/s for the gravity analysis and updated afterwards.
    # The body forces are passed as strings: OpenSeesPy 3.8.0 and earlier read them as
    # zero when they are given as Python floats.
    ops.element('SSPbrickUP', j, *nodes, layer, uBulk[layer - 1], 1.0,
                1.0, 1.0, 1.0, eVoid[layer - 1], alpha, str(xWgt), str(yWgt), str(zWgt))
print('Finished creating soil elements...')

# write the coordinates of the soil nodes for plotResults.py
with open('nodes.out', 'w') as f:
    for n in ops.getNodeTags():
        print(n, *ops.nodeCoord(n), file=f)

#-----------------------------------------------------------------------------------------
#  6. LYSMER DASHPOTS AT THE BASE
#-----------------------------------------------------------------------------------------

ops.model('BasicBuilder', '-ndm', 3, '-ndf', 3)

rockVS = 700.0
rockDen = 2.5
dashpotC = rockVS * rockDen * colWidth * colWidth

dashF = nNodeT + 1
dashX = nNodeT + 2
dashZ = nNodeT + 3
ops.node(dashF, 0.0, 0.0, 0.0)
ops.node(dashX, 0.0, 0.0, 0.0)
ops.node(dashZ, 0.0, 0.0, 0.0)
ops.fix(dashF, 1, 1, 1)
ops.fix(dashX, 0, 1, 1)
ops.fix(dashZ, 1, 1, 0)
ops.equalDOF(1, dashX, 1)
ops.equalDOF(1, dashZ, 3)

ops.uniaxialMaterial('Viscous', numLayers + 1, dashpotC, 1)
ops.element('zeroLength', nElemT + 1, dashF, dashX, '-mat', numLayers + 1, '-dir', 1)
ops.element('zeroLength', nElemT + 2, dashF, dashZ, '-mat', numLayers + 1, '-dir', 3)
print('Finished creating dashpots...')

#-----------------------------------------------------------------------------------------
#  7. GRAVITY ANALYSIS
#-----------------------------------------------------------------------------------------

ops.model('BasicBuilder', '-ndm', 3, '-ndf', 4)

ops.recorder('Node', '-file', 'Gdisplacement.out', '-time', '-nodeRange', 1, nNodeT, '-dof', 1, 2, 3, 'disp')
ops.recorder('Node', '-file', 'GporePressure.out', '-time', '-nodeRange', 1, nNodeT, '-dof', 4, 'vel')
ops.recorder('Element', '-file', 'Gstress.out', '-time', '-eleRange', 1, nElemT, 'stress')

# Newmark parameters
gamma = 0.5
beta = 0.25

# elastic gravity analysis
for i in range(1, numLayers + 1):
    ops.updateMaterialStage('-material', i, '-stage', 0)

ops.constraints('Penalty', 1.e14, 1.e14)
ops.test('NormDispIncr', 1e-5, 30, 1)
ops.algorithm('Newton')
ops.numberer('Plain')
ops.system('SparseGeneral')
ops.integrator('Newmark', gamma, beta)
ops.analysis('Transient')

startT = time.time()
ops.analyze(20, 5.0e2)
print('Finished with elastic gravity analysis...')

# plastic gravity analysis
for i in range(1, numLayers + 1):
    ops.updateMaterialStage('-material', i, '-stage', 1)
ops.analyze(40, 5.0e-2)
print('Finished with plastic gravity analysis...')

#-----------------------------------------------------------------------------------------
#  8. UPDATE THE PERMEABILITIES FOR THE DYNAMIC ANALYSIS
#-----------------------------------------------------------------------------------------

for j in range(1, nElemT + 1):
    k = perm[eleLayer[j - 1] - 1]
    ops.setParameter('-val', k, '-ele', j, 'xPerm')
    ops.setParameter('-val', k, '-ele', j, 'yPerm')
    ops.setParameter('-val', k, '-ele', j, 'zPerm')
print('Finished updating permeabilities...')

#-----------------------------------------------------------------------------------------
#  9. DYNAMIC ANALYSIS
#-----------------------------------------------------------------------------------------

# reset time and analysis, create the recorders for the dynamic analysis
ops.setTime(0.0)
ops.wipeAnalysis()
ops.remove('recorders')

recDT = 10 * motionDT
ops.recorder('Node', '-file', 'displacement.out', '-time', '-dT', recDT, '-nodeRange', 1, nNodeT, '-dof', 1, 2, 3, 'disp')
ops.recorder('Node', '-file', 'acceleration.out', '-time', '-dT', recDT, '-nodeRange', 1, nNodeT, '-dof', 1, 2, 3, 'accel')
ops.recorder('Node', '-file', 'porePressure.out', '-time', '-dT', recDT, '-nodeRange', 1, nNodeT, '-dof', 4, 'vel')
ops.recorder('Element', '-file', 'stress.out', '-time', '-dT', recDT, '-eleRange', 1, nElemT, 'stress')
ops.recorder('Element', '-file', 'strain.out', '-time', '-dT', recDT, '-eleRange', 1, nElemT, 'strain')

# the motion is applied as a force in x at the base: dashpot coefficient x input velocity
ops.timeSeries('Path', 1, '-dt', motionDT, '-filePath', velocityFile, '-factor', dashpotC)
ops.pattern('Plain', 10, 1)
ops.load(1, 1.0, 0.0, 0.0, 0.0)

ops.constraints('Penalty', 1.e14, 1.e14)
ops.test('NormDispIncr', 1.0e-3, 55, 1)
ops.algorithm('KrylovNewton')
ops.numberer('Plain')
ops.system('SparseGeneral')
ops.integrator('Newmark', gamma, beta)
ops.analysis('Transient')

dT = motionDT
nSteps = motionSteps
ok = ops.analyze(nSteps, dT)

# if the analysis fails, continue to the end of the motion with smaller time steps
tFinal = nSteps * dT
for factor in (2, 4):
    if ok == 0:
        break
    dTsub = dT / factor
    print(f'did not converge at time {ops.getTime()}, continuing with dT = {dTsub}')
    ok = ops.analyze(int(round((tFinal - ops.getTime()) / dTsub)), dTsub)

endT = time.time()
print('Finished with dynamic analysis...')
print(f'Analysis execution time: {endT - startT:.0f} seconds')

ops.wipe()
