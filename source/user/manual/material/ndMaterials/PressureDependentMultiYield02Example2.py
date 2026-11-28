# single BrickUP element with pressure dependent material.
# subjected to 1D sinusoidal base shaking
# Written by Jinchi Lu and Zhaohui Yang (May 2004); Python version of the Tcl example

import math
import openseespy.opensees as ops

ops.wipe()
friction = 31.0         # friction angle
phaseTransform = 26.0   # phase transformation angle
G1 = 9.e4
B1 = 22.e4
gamma = 0.600           # Newmark integration parameter

dt = 0.01               # time step for analysis
numSteps = 2500         # number of time steps
rhoS = 1.80             # saturated mass density
rhoF = 1.00             # fluid mass density

Bfluid = 2.2e6          # fluid bulk modulus
perm = 1.e-5            # permeability (m/s)
accGravity = 9.81       # acceleration of gravity
perm = perm / accGravity / rhoF   # actual value used in computation
matTag = 1              # material tag

accMul = 1.0            # acceleration multiplier
inclination = 0.0

massProportionalDamping = 0.0
InitStiffnessProportionalDamping = 0.002

gravityX = accGravity * math.sin(math.radians(inclination))    # gravity acceleration in X direction
gravityY = 0.0                                                 # gravity acceleration in Y direction
gravityZ = -accGravity * math.cos(math.radians(inclination))   # gravity acceleration in Z direction

ndm = 3                 # space dimension

ops.model('basic', '-ndm', ndm, '-ndf', 4)

ops.nDMaterial('PressureDependMultiYield02', matTag, ndm, rhoS, G1, B1, friction, 0.1, 80, 0.5,
               phaseTransform, 0.067, 0.23, 0.06, 0.27)

ops.node(1, 0.0, 0.0, 0.0)
ops.node(2, 0.0, 0.0, 1.0)
ops.node(3, 0.0, 1.0, 0.0)
ops.node(4, 0.0, 1.0, 1.0)
ops.node(5, 1.0, 0.0, 0.0)
ops.node(6, 1.0, 0.0, 1.0)
ops.node(7, 1.0, 1.0, 0.0)
ops.node(8, 1.0, 1.0, 1.0)

ops.element('brickUP', 1, 1, 5, 7, 3, 2, 6, 8, 4, matTag, Bfluid, rhoF, perm, perm, perm, gravityX, gravityY, gravityZ)

ops.updateMaterialStage('-material', matTag, '-stage', 0)

for nd in (1, 3, 5, 7):          # base nodes: displacements fixed, pore pressure free
    ops.fix(nd, 1, 1, 1, 0)
for nd in (2, 4, 6, 8):          # top nodes: y fixed, pore pressure fixed (drained surface)
    ops.fix(nd, 0, 1, 0, 1)

# tied nodes around
ops.equalDOF(2, 4, 1, 3)
ops.equalDOF(2, 6, 1, 3)
ops.equalDOF(2, 8, 1, 3)

nodeList = list(range(1, 9))
elementList = [1]

# GRAVITY APPLICATION (elastic behavior)
ops.numberer('Plain')
ops.system('ProfileSPD')
ops.test('NormDispIncr', 1.0e-8, 20, 1)
ops.algorithm('KrylovNewton')
ops.constraints('Penalty', 1.e18, 1.e18)
nw = 1.5
ops.integrator('Newmark', nw, (nw + 0.5)**2 / 4)
ops.analysis('Transient')

ops.analyze(10, 5.0)

# switch the material to plastic
ops.updateMaterialStage('-material', matTag, '-stage', 1)

ops.analyze(10, 50.0)

ops.setTime(0.0)   # reset time, otherwise reference time is not zero for time history analysis
ops.wipeAnalysis()

# create recorders
ops.recorder('Node', '-file', 'disp', '-time', '-node', *nodeList, '-dof', 1, 2, 3, '-dT', 0.01, 'disp')
ops.recorder('Node', '-file', 'acc', '-time', '-node', *nodeList, '-dof', 1, 2, 3, '-dT', 0.01, 'accel')
ops.recorder('Node', '-file', 'pwp', '-time', '-node', *nodeList, '-dof', 4, '-dT', 0.01, 'vel')
for ip in (1, 3, 5):
    ops.recorder('Element', '-ele', *elementList, '-time', '-file', f'stress{ip}', '-dT', 0.01, 'material', ip, 'stress')
    ops.recorder('Element', '-ele', *elementList, '-time', '-file', f'strain{ip}', '-dT', 0.01, 'material', ip, 'strain')

# create dynamic time history analysis
ops.timeSeries('Sine', 1, 0.0, 10.0, 1.0, '-factor', accMul)
ops.pattern('UniformExcitation', 1, 1, '-accel', 1)
ops.integrator('Newmark', gamma, (gamma + 0.5)**2 / 4)
ops.rayleigh(massProportionalDamping, 0.0, InitStiffnessProportionalDamping, 0.0)
ops.constraints('Penalty', 1.e18, 1.e18)
ops.test('NormDispIncr', 1.0e-3, 25, 0)
ops.algorithm('KrylovNewton')
ops.system('ProfileSPD')
ops.numberer('Plain')
ops.analysis('VariableTransient')

# perform the analysis
ops.analyze(numSteps, dt, dt / 64, dt, 15)

ops.wipe()   # flush output stream
