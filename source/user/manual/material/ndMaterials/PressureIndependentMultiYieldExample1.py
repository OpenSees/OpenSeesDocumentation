# Created by Zhaohui Yang (zhyang@ucsd.edu); Python version of the Tcl example
# elastic pressure independent material
# plane strain, single element, dynamic analysis (input motion: sinusoidal acceleration at base)
# SI units (m, s, KN, ton)
#
#         4     3
#         -------
#         |     |
#         |     |
#         |     |
#        1-------2   (nodes 1 and 2 fixed)
#         ^     ^
#          <--> input motion: sinusoidal acceleration at base

import math
import openseespy.opensees as ops

ops.wipe()

# some user defined variables
accMul = 9.81
massDen = 2.0            # solid mass density
fluidDen = 1.0           # fluid mass density
massProportionalDamping = 0.0
stiffnessProportionalDamping = 0.001
cohesion = 30.0
peakShearStrain = 0.1
E1 = 90000.0             # Young's modulus
poisson1 = 0.40
G = E1 / (2 * (1 + poisson1))
B = E1 / (3 * (1 - 2 * poisson1))
press = 0.0              # isotropic consolidation pressure on quad element(s)
period = 1.0             # period of applied sinusoidal load
deltaT = 0.01            # time step for analysis
numSteps = 2000          # number of analysis steps
gamma = 0.5              # Newmark integration parameter
inclination = 0.0
unitWeightX = (massDen - fluidDen) * 9.81 * math.sin(math.radians(inclination))   # buoyant unit weight in X direction
unitWeightY = -(massDen - fluidDen) * 9.81 * math.cos(math.radians(inclination))  # buoyant unit weight in Y direction

# create the model builder
ops.model('basic', '-ndm', 2, '-ndf', 2)

# define material and properties
ops.nDMaterial('PressureIndependMultiYield', 2, 2, massDen, G, B, cohesion, peakShearStrain)
ops.nDMaterial('FluidSolidPorous', 1, 2, 2, 2.2e6)

# define the nodes
ops.node(1, 0.0, 0.0)
ops.node(2, 1.0, 0.0)
ops.node(3, 1.0, 1.0)
ops.node(4, 0.0, 1.0)

# define the element: thick, type, matTag, press, density, gravity
ops.element('quad', 1, 1, 2, 3, 4, 1.0, 'PlaneStrain', 2, press, 0.0, unitWeightX, unitWeightY)

ops.updateMaterialStage('-material', 2, '-stage', 0)

# fix the base in vertical direction
ops.fix(1, 1, 1)
ops.fix(2, 1, 1)

# GRAVITY APPLICATION (elastic behavior)
ops.system('ProfileSPD')
ops.test('NormDispIncr', 1.0e-12, 25, 0)
ops.constraints('Transformation')
ops.integrator('LoadControl', 1, 1, 1, 1)
ops.algorithm('Newton')
ops.numberer('RCM')
ops.analysis('Static')
ops.analyze(2)

# NOW APPLY LOADING SEQUENCE AND ANALYZE
ops.setTime(0.0)
ops.wipeAnalysis()

ops.equalDOF(3, 4, 1, 2)   # tie nodes 3 and 4

# create a load pattern: sinusoidal base acceleration
ops.timeSeries('Sine', 1, 0.0, 10.0, period, '-factor', accMul)
ops.pattern('UniformExcitation', 1, 1, '-accel', 1)

# create the analysis
ops.constraints('Penalty', 1.0e18, 1.0e18)
ops.test('NormDispIncr', 1.0e-12, 25, 0)
ops.algorithm('Newton')
ops.numberer('RCM')
ops.system('ProfileSPD')
ops.rayleigh(massProportionalDamping, 0.0, stiffnessProportionalDamping, 0.0)
ops.integrator('Newmark', gamma, (gamma + 0.5)**2 / 4)
ops.analysis('VariableTransient')

# create the recorders
ops.recorder('Node', '-file', 'disp.out', '-time', '-node', 1, 2, 3, 4, '-dof', 1, 2, '-dT', 0.01, 'disp')
ops.recorder('Node', '-file', 'acce.out', '-time', '-node', 1, 2, 3, 4, '-dof', 1, 2, '-dT', 0.01, 'accel')
ops.recorder('Element', '-ele', 1, '-time', '-file', 'stress1.out', '-dT', 0.01, 'material', 1, 'stress')
ops.recorder('Element', '-ele', 1, '-time', '-file', 'strain1.out', '-dT', 0.01, 'material', 1, 'strain')
ops.recorder('Element', '-ele', 1, '-time', '-file', 'stress3.out', '-dT', 0.01, 'material', 3, 'stress')
ops.recorder('Element', '-ele', 1, '-time', '-file', 'strain3.out', '-dT', 0.01, 'material', 3, 'strain')

# analyze
ops.analyze(numSteps, deltaT, deltaT / 100, deltaT, 10)

ops.wipe()   # flush output stream
