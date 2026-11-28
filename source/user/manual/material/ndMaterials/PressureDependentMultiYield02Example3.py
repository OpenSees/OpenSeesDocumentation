# single 20_8_BrickUP element with pressure dependent material.
# subjected to 1D sinusoidal base shaking
# Written by Jinchi Lu (May 2004); Python version of the Tcl example

import math
import openseespy.opensees as ops

matOpt = 1              # 1 = pressure depend; 2 = pressure independ
ops.wipe()

friction = 31.0         # friction angle
phaseTransform = 26.0   # phase transformation angle
G1 = 9.e4
B1 = 22.e4
gamma = 0.600           # Newmark integration parameter

dT = 0.01               # time step for analysis
numSteps = 2500         # number of time steps
rhoS = 1.80             # saturated mass density
rhoF = 1.00             # fluid mass density

Bfluid = 2.2e6          # fluid bulk modulus
perm = 1.e-5            # permeability (m/s)
accGravity = 9.81       # acceleration of gravity
perm = perm / accGravity / rhoF   # actual value used in computation

accMul = 2.0            # acceleration multiplier
inclination = 0.0

massProportionalDamping = 0.0
InitStiffnessProportionalDamping = 0.003

gravityX = accGravity * math.sin(math.radians(inclination))    # gravity acceleration in X direction
gravityY = 0.0                                                 # gravity acceleration in Y direction
gravityZ = -accGravity * math.cos(math.radians(inclination))   # gravity acceleration in Z direction

# corner nodes: 3 displacements and the pore pressure
ops.model('basic', '-ndm', 3, '-ndf', 4)
ops.node(1, 0.0, 0.0, 0.0)
ops.node(2, 1.0, 0.0, 0.0)
ops.node(3, 1.0, 1.0, 0.0)
ops.node(4, 0.0, 1.0, 0.0)
ops.node(5, 0.0, 0.0, 1.0)
ops.node(6, 1.0, 0.0, 1.0)
ops.node(7, 1.0, 1.0, 1.0)
ops.node(8, 0.0, 1.0, 1.0)

for nd in (1, 2, 3, 4):          # base corner nodes
    ops.fix(nd, 1, 1, 1, 0)
for nd in (5, 6, 7, 8):          # top corner nodes
    ops.fix(nd, 0, 1, 0, 1)

# mid-edge nodes: 3 displacements only
ops.model('basic', '-ndm', 3, '-ndf', 3)
ops.node(9, 0.5, 0.0, 0.0)
ops.node(10, 1.0, 0.5, 0.0)
ops.node(11, 0.5, 1.0, 0.0)
ops.node(12, 0.0, 0.5, 0.0)
ops.node(13, 0.5, 0.0, 1.0)
ops.node(14, 1.0, 0.5, 1.0)
ops.node(15, 0.5, 1.0, 1.0)
ops.node(16, 0.0, 0.5, 1.0)
ops.node(17, 0.0, 0.0, 0.5)
ops.node(18, 1.0, 0.0, 0.5)
ops.node(19, 1.0, 1.0, 0.5)
ops.node(20, 0.0, 1.0, 0.5)

for nd in (9, 10, 11, 12):       # base mid-edge nodes
    ops.fix(nd, 1, 1, 1)
for nd in range(13, 21):         # other mid-edge nodes
    ops.fix(nd, 0, 1, 0)

# tied nodes around
for nd in (6, 7, 8, 13, 14, 15, 16):
    ops.equalDOF(5, nd, 1, 3)
for nd in (18, 19, 20):
    ops.equalDOF(17, nd, 1, 3)

# define material and properties
if matOpt == 1:
    ops.nDMaterial('PressureDependMultiYield02', 1, 3, rhoS, G1, B1, friction, 0.1, 80, 0.5,
                   phaseTransform, 0.067, 0.23, 0.06, 0.27)
elif matOpt == 2:
    ops.nDMaterial('PressureIndependMultiYield', 2, 3, 1.8, 4.e4, 2.e5, 40, 0.1)

ops.element('20_8_BrickUP', 1, *range(1, 21), matOpt, Bfluid, rhoF, perm, perm, perm, gravityX, gravityY, gravityZ)

# nodes for the recorders
SnodeList = list(range(1, 21))
FnodeList = list(range(1, 9))

# GRAVITY APPLICATION (elastic behavior)
ops.numberer('Plain')
ops.system('ProfileSPD')
ops.test('NormDispIncr', 1.0e-8, 20, 1)
ops.algorithm('KrylovNewton')
ops.constraints('Penalty', 1.e18, 1.e18)
nw = 1.5
ops.integrator('Newmark', nw, (nw + 0.5)**2 / 4)
ops.analysis('Transient')

ops.analyze(10, 5.e3)

# switch the material to plastic
ops.updateMaterialStage('-material', matOpt, '-stage', 1)
ops.analyze(10, 10.0)

ops.setTime(0.0)   # reset time, otherwise reference time is not zero for time history analysis
ops.wipeAnalysis()

ops.recorder('Node', '-file', 'disp', '-time', '-node', *SnodeList, '-dof', 1, 2, 3, '-dT', dT, 'disp')
ops.recorder('Node', '-file', 'pwp', '-time', '-node', *FnodeList, '-dof', 4, '-dT', dT, 'vel')
ops.recorder('Node', '-file', 'acc', '-time', '-node', *SnodeList, '-dof', 1, 2, 3, '-dT', dT, 'accel')
for ip in (1, 5, 17):
    ops.recorder('Element', '-ele', 1, '-time', '-file', f'stress{ip}', '-dT', dT, 'material', ip, 'stress')
    ops.recorder('Element', '-ele', 1, '-time', '-file', f'strain{ip}', '-dT', dT, 'material', ip, 'strain')

# create dynamic time history analysis
ops.timeSeries('Sine', 1, 0.0, 10.0, 1.0, '-factor', accMul)
ops.pattern('UniformExcitation', 1, 1, '-accel', 1)

ops.rayleigh(massProportionalDamping, 0.0, InitStiffnessProportionalDamping, 0.0)
ops.integrator('Newmark', gamma, (gamma + 0.5)**2 / 4)
ops.constraints('Penalty', 1.e18, 1.e18)
ops.test('NormDispIncr', 1.0e-3, 25, 0)
ops.algorithm('KrylovNewton')
ops.system('ProfileSPD')
ops.numberer('Plain')
ops.analysis('VariableTransient')

# perform the analysis
ops.analyze(numSteps, dT, dT / 64, dT, 15)

ops.wipe()   # flush output stream
