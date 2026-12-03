###########################################################
#                                                         #
# Effective stress site response analysis for a layered   #
# soil profile located on a 2% slope and underlain by an  #
# elastic half-space.  9-node quadUP elements are used.   #
# The finite rigidity of the elastic half space is        #
# considered through the use of a viscous damper at the   #
# base.                                                   #
#                                                         #
#   Created by:  Chris McGann                             #
#                HyungSuk Shin                            #
#                Pedro Arduino                            #
#                Peter Mackenzie-Helnwein                 #
#              --University of Washington--               #
#                                                         #
#   Python version of freeFieldEffective.tcl              #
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

# grade of slope (%), set to 0.0 for level ground
grade = 2.0

# layer thicknesses (m), listed from the base of the column up:
#   layer 1 = dense sand, layer 2 = saturated loose sand, layer 3 = dry loose sand.
# The water table is at the bottom of layer 3, i.e. layer 3 is the dry crust.
layerThick = [20.0, 8.0, 2.0]

# target element height (m); each layer is divided into equal elements close to this size
eleSize = 0.5

# width of the soil column (m)
colWidth = 2.0

# input motion: velocity time history file, its time step (s) and number of points
velocityFile = 'velocityHistory.out'
motionDT = 0.005
motionSteps = 7990

#-----------------------------------------------------------------------------------------
#  2. MESH GEOMETRY
#-----------------------------------------------------------------------------------------

# Each 9-node element spans three rows of nodes. Starting at the base, step up through
# the layers, recording the elevation of every row of nodes and the layer of each element.
rowY = [0.0]
eleLayer = []
yBase = 0.0
for layer, thick in enumerate(layerThick, start=1):
    nEle = max(1, int(thick / eleSize + 0.5))
    dy = thick / nEle
    for k in range(1, nEle + 1):
        rowY.append(yBase + (k - 0.5) * dy)
        rowY.append(yBase + k * dy)
        eleLayer.append(layer)
    yBase += thick
soilThick = yBase
waterTable = layerThick[-1]
numLayers = len(layerThick)
nElemT = len(eleLayer)
nRows = len(rowY)
print(f'soil thickness: {soilThick} m, {nElemT} elements, {3 * nRows} soil nodes')

#-----------------------------------------------------------------------------------------
#  3. NODES, FIXITIES AND PERIODIC BOUNDARY CONDITIONS
#-----------------------------------------------------------------------------------------

# Nodes are numbered row by row, three to a row: node 3r-2 on the left side, 3r-1 in the
# center and 3r on the right side of row r. Corner nodes of the elements (every other row,
# on the sides) carry pore pressure and have 3 DOF; all other nodes have 2 DOF.

# corner nodes (ux, uy, p)
ops.model('BasicBuilder', '-ndm', 2, '-ndf', 3)
cornerNodes = []
with open('cornerNodes.out', 'w') as meshFile:
    for r in range(1, nRows + 1, 2):
        y = rowY[r - 1]
        for nodeTag, x in ((3 * r - 2, 0.0), (3 * r, colWidth)):
            ops.node(nodeTag, x, y)
            cornerNodes.append(nodeTag)
            meshFile.write(f'{nodeTag} {x} {y}\n')

            # pore pressure is zero (drained) above the water table
            if y >= soilThick - waterTable - 1.0e-6:
                ops.fix(nodeTag, 0, 0, 1)

# remaining nodes (ux, uy)
ops.model('BasicBuilder', '-ndm', 2, '-ndf', 2)
for r in range(1, nRows + 1):
    y = rowY[r - 1]
    ops.node(3 * r - 1, colWidth / 2.0, y)
    if r % 2 == 0:
        ops.node(3 * r - 2, 0.0, y)
        ops.node(3 * r, colWidth, y)

# base of the column is fixed vertically
ops.fix(1, 0, 1, 0)
ops.fix(2, 0, 1)
ops.fix(3, 0, 1, 0)

# periodic boundary: all nodes at the same elevation move together
for r in range(1, nRows + 1):
    ops.equalDOF(3 * r - 2, 3 * r - 1, 1, 2)
    ops.equalDOF(3 * r - 2, 3 * r, 1, 2)
print('Finished creating nodes and boundary conditions...')

#-----------------------------------------------------------------------------------------
#  4. SOIL MATERIALS
#-----------------------------------------------------------------------------------------

# body force accelerations: components of gravity parallel and normal to the slope
g = -9.81
slope = math.atan(grade / 100.0)
xWgt = g * math.sin(slope)
yWgt = g * math.cos(slope)

# layer 1: dense sand
ops.nDMaterial('PressureDependMultiYield02', 1, 2, 2.45, 1.3e5, 2.6e5, 39, 0.1,
               101.0, 0.5, 26, 0.010, 0.0, 0.35,
               0.0, 20, 5.0, 3.0, 1.0,
               0.0, 0.47, 0.9, 0.02, 0.7, 101.0)
# layer 2: saturated loose sand
ops.nDMaterial('PressureDependMultiYield02', 2, 2, 2.24, 9.0e4, 2.2e5, 32, 0.1,
               101.0, 0.5, 26, 0.067, 0.23, 0.06,
               0.27, 20, 5.0, 3.0, 1.0,
               0.0, 0.77, 0.9, 0.02, 0.7, 101.0)
# layer 3: dry loose sand
ops.nDMaterial('PressureDependMultiYield02', 3, 2, 1.8, 9.0e4, 2.2e5, 32, 0.1,
               101.0, 0.5, 26, 0.067, 0.23, 0.06,
               0.27, 20, 5.0, 3.0, 1.0,
               0.0, 0.77, 0.9, 0.02, 0.7, 101.0)

# undrained bulk modulus (kPa) and permeability (m/s) of each layer
uBulk = [6.88e6, 5.06e6, 5.0e-6]
perm = [1.0e-4, 1.0e-4, 1.0e-4]

#-----------------------------------------------------------------------------------------
#  5. SOIL ELEMENTS
#-----------------------------------------------------------------------------------------

with open('elements.out', 'w') as meshFile:
    for j in range(1, nElemT + 1):
        layer = eleLayer[j - 1]

        # node numbers: 4 corners counter-clockwise, then 4 mid-side nodes, then the center
        n1 = 6 * j - 5
        nodes = [n1, n1 + 2, n1 + 8, n1 + 6, n1 + 1, n1 + 5, n1 + 7, n1 + 3, n1 + 4]

        # permeabilities are set to 1.0 m/s for the gravity analysis and updated afterwards
        ops.element('9_4_QuadUP', j, *nodes, 1.0, layer, uBulk[layer - 1],
                    1.0, 1.0, 1.0, xWgt, yWgt)
        meshFile.write(f'{j} {rowY[2 * j - 1]} {layer}\n')
print('Finished creating soil elements...')

#-----------------------------------------------------------------------------------------
#  6. LYSMER DASHPOT AT THE BASE
#-----------------------------------------------------------------------------------------

rockVS = 700.0
rockDen = 2.5
dashpotC = rockVS * rockDen * colWidth

dashF = 3 * nRows + 1
dashS = 3 * nRows + 2
ops.node(dashF, 0.0, 0.0)
ops.node(dashS, 0.0, 0.0)
ops.fix(dashF, 1, 1)
ops.fix(dashS, 0, 1)
ops.equalDOF(1, dashS, 1)

ops.uniaxialMaterial('Viscous', numLayers + 1, dashpotC, 1)
ops.element('zeroLength', nElemT + 1, dashF, dashS, '-mat', numLayers + 1, '-dir', 1)
print('Finished creating dashpot...')

#-----------------------------------------------------------------------------------------
#  7. GRAVITY ANALYSIS
#-----------------------------------------------------------------------------------------

ops.recorder('Node', '-file', 'Gdisplacement.out', '-time', '-node', *cornerNodes, '-dof', 1, 2, 'disp')
ops.recorder('Node', '-file', 'GporePressure.out', '-time', '-node', *cornerNodes, '-dof', 3, 'vel')
ops.recorder('Element', '-file', 'Gstress.out', '-time', '-eleRange', 1, nElemT, 'material', 9, 'stress')

# Newmark parameters
gamma = 0.5
beta = 0.25

# elastic gravity analysis
for i in range(1, numLayers + 1):
    ops.updateMaterialStage('-material', i, '-stage', 0)

ops.constraints('Penalty', 1.e14, 1.e14)
ops.test('NormDispIncr', 1e-4, 35, 1)
ops.algorithm('KrylovNewton')
ops.numberer('RCM')
ops.system('ProfileSPD')
ops.integrator('Newmark', gamma, beta)
ops.analysis('Transient')

startT = time.time()
ops.analyze(10, 5.0e2)
print('Finished with elastic gravity analysis...')

# plastic gravity analysis
for i in range(1, numLayers + 1):
    ops.updateMaterialStage('-material', i, '-stage', 1)
ops.analyze(40, 5.0e-2)
print('Finished with plastic gravity analysis...')

#-----------------------------------------------------------------------------------------
#  8. UPDATE THE PERMEABILITIES FOR THE DYNAMIC ANALYSIS
#-----------------------------------------------------------------------------------------

# parameter tags start at 10001, above the other tags used in the model
for j in range(1, nElemT + 1):
    k = perm[eleLayer[j - 1] - 1]
    ops.parameter(10000 + 2 * j - 1, 'element', j, 'vPerm')
    ops.parameter(10000 + 2 * j, 'element', j, 'hPerm')
    ops.updateParameter(10000 + 2 * j - 1, k)
    ops.updateParameter(10000 + 2 * j, k)
print('Finished updating permeabilities...')

#-----------------------------------------------------------------------------------------
#  9. DYNAMIC ANALYSIS
#-----------------------------------------------------------------------------------------

# reset time and analysis, create the recorders for the dynamic analysis
ops.setTime(0.0)
ops.wipeAnalysis()
ops.remove('recorders')

recDT = 10 * motionDT
ops.recorder('Node', '-file', 'displacement.out', '-time', '-dT', recDT, '-node', *cornerNodes, '-dof', 1, 2, 'disp')
ops.recorder('Node', '-file', 'acceleration.out', '-time', '-dT', recDT, '-node', *cornerNodes, '-dof', 1, 2, 'accel')
ops.recorder('Node', '-file', 'porePressure.out', '-time', '-dT', recDT, '-node', *cornerNodes, '-dof', 3, 'vel')
ops.recorder('Element', '-file', 'stress.out', '-time', '-dT', recDT, '-eleRange', 1, nElemT, 'material', 9, 'stress')
ops.recorder('Element', '-file', 'strain.out', '-time', '-dT', recDT, '-eleRange', 1, nElemT, 'material', 9, 'strain')

# the motion is applied as a force at the base: dashpot coefficient x input velocity
ops.model('BasicBuilder', '-ndm', 2, '-ndf', 3)
ops.timeSeries('Path', 1, '-dt', motionDT, '-filePath', velocityFile, '-factor', dashpotC)
ops.pattern('Plain', 10, 1)
ops.load(1, 1.0, 0.0, 0.0)

# Rayleigh damping: 2% at 0.2 Hz and 20 Hz
damp = 0.02
omega1 = 2 * math.pi * 0.2
omega2 = 2 * math.pi * 20
a0 = 2 * damp * omega1 * omega2 / (omega1 + omega2)
a1 = 2 * damp / (omega1 + omega2)

ops.constraints('Penalty', 1.e16, 1.e16)
ops.test('NormDispIncr', 1.0e-3, 35, 1)
ops.algorithm('KrylovNewton')
ops.numberer('RCM')
ops.system('ProfileSPD')
ops.integrator('Newmark', gamma, beta)
ops.rayleigh(a0, a1, 0.0, 0.0)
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
