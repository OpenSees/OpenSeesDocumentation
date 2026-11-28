# Written by Jinchi Lu and Zhaohui Yang (May 2004); Python version of the Tcl example
# single 9-4 noded u-p element (9_4_QuadUP) with pressure dependent material,
# subjected to 1D sinusoidal base shaking

import openseespy.opensees as ops

ops.wipe()

matOpt = 1           # 1 = pressure depend; 2 = pressure independ
fmass = 1.0          # fluid mass density
smass = 2.0          # saturated soil mass density
G = 9.0e4
B = 2.2e5
bulk = 2.2e6         # fluid-solid combined bulk modulus
vperm = 5.e-6        # vertical permeability (m/s)
hperm = vperm        # horizontal permeability (m/s)

accGravity = 9.81    # acceleration of gravity
vperm = vperm / accGravity / fmass   # actual value used in computation
hperm = hperm / accGravity / fmass   # actual value used in computation
loadBias = 0.0       # static shear load, in percentage of gravity load (= sin(inclination angle))

accMul = 2.0         # acc. multiplier
period = 1.0         # period for applied sine wave
deltaT = 0.01        # time step for analysis
numSteps = 2500      # number of time steps
gamma = 0.6          # Newmark integration parameter

massProportionalDamping = 0.0
InitStiffnessProportionalDamping = 0.002

# BUILD MODEL
# corner nodes: 2 displacements and the pore pressure
ops.model('basic', '-ndm', 2, '-ndf', 3)
ops.node(1, 0.0, 0.0)
ops.node(2, 2.5, 0.0)
ops.node(3, 2.5, 2.0)
ops.node(4, 0.0, 2.0)

ops.fix(1, 1, 1, 0)
ops.fix(2, 1, 1, 0)
ops.fix(3, 0, 0, 1)
ops.fix(4, 0, 0, 1)
ops.equalDOF(3, 4, 1, 2)

# mid-side and center nodes: 2 displacements only
ops.model('basic', '-ndm', 2, '-ndf', 2)
ops.node(5, 1.25, 0.0)
ops.node(6, 2.5, 1.0)
ops.node(7, 1.25, 2.0)
ops.node(8, 0.0, 1.0)
ops.node(9, 1.25, 1.0)

ops.fix(5, 1, 1)
ops.equalDOF(3, 7, 1, 2)
ops.equalDOF(6, 8, 1, 2)
ops.equalDOF(6, 9, 1, 2)

gravY = -accGravity           # calc. gravity
gravX = -gravY * loadBias

# define material and properties
if matOpt == 1:
    ops.nDMaterial('PressureDependMultiYield02', 1, 2, 1.8, G, B, 32, 0.1, 80, 0.5,
                   26.0, 0.067, 0.23, 0.06, 0.27)
elif matOpt == 2:
    ops.nDMaterial('PressureIndependMultiYield', 2, 2, 1.8, 4.e4, 2.e5, 40, 0.1)

#          ele, nodes, thick, matTag, bulk, mDensity, perm1, perm2, gravity
ops.element('9_4_QuadUP', 1, 1, 2, 3, 4, 5, 6, 7, 8, 9, 1.0, matOpt, bulk, fmass, hperm, vperm, gravX, gravY)

# set material to elastic for gravity loading
ops.updateMaterialStage('-material', matOpt, '-stage', 0)

# nodes for the recorders
SnodeList = list(range(1, 10))
FnodeList = list(range(1, 5))

# GRAVITY APPLICATION (elastic behavior)
ops.numberer('RCM')
ops.system('ProfileSPD')
ops.test('NormDispIncr', 1.0e-8, 30, 0)
ops.algorithm('KrylovNewton')
ops.constraints('Penalty', 1.e18, 1.e18)
nw = 1.5
ops.integrator('Newmark', nw, (nw + 0.5)**2 / 4)
ops.analysis('Transient')

ops.analyze(10, 5.e3)

ops.updateMaterialStage('-material', matOpt, '-stage', 1)

ops.analyze(100, 1.0)

# rezero time
ops.wipeAnalysis()
ops.setTime(0.0)

# NOW APPLY LOADING SEQUENCE AND ANALYZE (plastic)
# base input motion
ops.timeSeries('Sine', 1, 0.0, 10.0, period, '-factor', accMul)
ops.pattern('UniformExcitation', 1, 1, '-accel', 1)

ops.recorder('Node', '-file', 'disp', '-time', '-node', *SnodeList, '-dof', 1, 2, '-dT', deltaT, 'disp')
ops.recorder('Node', '-file', 'pwp', '-time', '-node', *FnodeList, '-dof', 3, '-dT', deltaT, 'vel')
ops.recorder('Node', '-file', 'acc', '-time', '-node', *SnodeList, '-dof', 1, 2, '-dT', deltaT, 'accel')
for ip in (1, 5, 9):
    ops.recorder('Element', '-ele', 1, '-time', '-file', f'stress{ip}', '-dT', deltaT, 'material', ip, 'stress')
    ops.recorder('Element', '-ele', 1, '-time', '-file', f'strain{ip}', '-dT', deltaT, 'material', ip, 'strain')

ops.constraints('Penalty', 1.e18, 1.e18)
ops.test('NormDispIncr', 1.e-4, 25, 0)
ops.numberer('RCM')
ops.algorithm('KrylovNewton')
ops.system('ProfileSPD')
ops.integrator('Newmark', gamma, (gamma + 0.5)**2 / 4)
ops.rayleigh(massProportionalDamping, 0.0, InitStiffnessProportionalDamping, 0.0)
ops.analysis('VariableTransient')

ops.analyze(numSteps, deltaT, deltaT / 100, deltaT, 15)

ops.wipe()   # flush output stream
