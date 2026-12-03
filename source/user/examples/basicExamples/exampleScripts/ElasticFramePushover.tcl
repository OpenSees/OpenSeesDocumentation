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
# Date: January 2011

#
# set some parameter
#
set ft  12.0
set Load1 1185.0; 
set Load2 1185.0; 
set Load3  970.0;
set numOrthogBays 4; # bays in orthogonal direction, the frame is on the building perimeter

# set distributed loads on frame beams: perimeter frame carries half an orthogonal bay
set frameFrac [expr 1.0/(2*$numOrthogBays)]
set w1  [expr $frameFrac*$Load1/(90*$ft)];   # frame 90 ft long
set w2  [expr $frameFrac*$Load2/(90*$ft)]
set w3  [expr $frameFrac*$Load3/(90*$ft)]

# set gravity column loads: frame is 1 of 2 lateral frames so is responsible for half the
# floor load for PDelta, the part not on the frame beams goes on the gravity column (3/8 for 4 bays)
set gravFrac [expr 0.5 - $frameFrac]
set P1  [expr $gravFrac*$Load1]
set P2  [expr $gravFrac*$Load2]
set P3  [expr $gravFrac*$Load3]

# ------------------------------
# Start of model generation
# ------------------------------

# Remove existing model
wipe

# Create ModelBuilder (with two-dimensions and 2 DOF/node)
model BasicBuilder -ndm 2 -ndf 3

# Create nodes
# ------------

# Create nodes & add to Domain - command: node nodeId xCrd yCrd
node 1     0.0   0.0 
node 2   360.0   0.0 
node 3   720.0   0.0 
node 4  1080.0   0.0 
node 5    0.0  162.0
node 6  360.0  162.0
node 7  720.0  162.0
node 8 1080.0  162.0
node 9     0.0 324.0
node 10  360.0 324.0
node 11  720.0 324.0
node 12 1080.0 324.0
node 13    0.0 486.0
node 14  360.0 486.0
node 15  720.0 486.0
node 16 1080.0 486.0

# Set the boundary conditions - command: fix nodeID xResrnt? yRestrnt? rZRestrnt?
fix 1 1 1 1
fix 2 1 1 1
fix 3 1 1 1
fix 4 1 1 1

# Define geometric transformations for beam-column elements
geomTransf Linear 1; # beams
geomTransf PDelta 2; # columns

# Define elastic sections - command: section Elastic secTag E A Iz
set E 29000.0
section Elastic 1 $E 75.6 3400.0; # W14X257
section Elastic 2 $E 91.4 4330.0; # W14X311
section Elastic 3 $E 34.7 5900.0; # W33X118
section Elastic 4 $E 34.2 4930.0; # W30X116
section Elastic 5 $E 20.1 1830.0; # W24X68

# Define beam integrations - command: beamIntegration Lobatto tag secTag numIntgrPts
set np 5
beamIntegration Lobatto 1 1 $np; # W14X257
beamIntegration Lobatto 2 2 $np; # W14X311
beamIntegration Lobatto 3 3 $np; # W33X118
beamIntegration Lobatto 4 4 $np; # W30X116
beamIntegration Lobatto 5 5 $np; # W24X68

# Define elements
# Create force-based beam-column elements
#   command: element forceBeamColumn eleID node1 node2 geomTransfTag integrationTag

# Define the Columns
element forceBeamColumn  1  1  5 2 1; # W14X257
element forceBeamColumn  2  5  9 2 1; # W14X257
element forceBeamColumn  3  9 13 2 1; # W14X257
element forceBeamColumn  4  2  6 2 2; # W14X311
element forceBeamColumn  5  6 10 2 2; # W14X311
element forceBeamColumn  6 10 14 2 2; # W14X311
element forceBeamColumn  7  3  7 2 2; # W14X311
element forceBeamColumn  8  7 11 2 2; # W14X311
element forceBeamColumn  9 11 15 2 2; # W14X311
element forceBeamColumn 10  4  8 2 1; # W14X257
element forceBeamColumn 11  8 12 2 1; # W14X257
element forceBeamColumn 12 12 16 2 1; # W14X257

# Define the Beams
element forceBeamColumn 13  5  6 1 3; # W33X118
element forceBeamColumn 14  6  7 1 3; # W33X118
element forceBeamColumn 15  7  8 1 3; # W33X118
element forceBeamColumn 16  9 10 1 4; # W30X116
element forceBeamColumn 17 10 11 1 4; # W30X116
element forceBeamColumn 18 11 12 1 4; # W30X116
element forceBeamColumn 19 13 14 1 5; # W24X68
element forceBeamColumn 20 14 15 1 5; # W24X68
element forceBeamColumn 21 15 16 1 5; # W24X68

# Define the gravity column
#   elastic columns with moment releases at both ends (-release 3) and the PDelta
#   transformation of the frame columns, axial stiffness 3 times a W14X311 column

# gravity column nodes, placed one bay to the right of the frame
node 17 1440.0   0.0
node 18 1440.0 162.0
node 19 1440.0 324.0
node 20 1440.0 486.0

# fix the base; with moments released there is no rotational stiffness at the other
# gravity column nodes, so fix their rotation
fix 17 1 1 1
fix 18 0 0 1
fix 19 0 0 1
fix 20 0 0 1

# create the elements
#   command: element elasticBeamColumn eleID node1 node2 A E Iz geomTransfTag -release relCode
set Agc [expr 3*91.4]
set Igc [expr 3*4330.0]
element elasticBeamColumn 22 17 18 $Agc $E $Igc 2 -release 3
element elasticBeamColumn 23 18 19 $Agc $E $Igc 2 -release 3
element elasticBeamColumn 24 19 20 $Agc $E $Igc 2 -release 3

# tie gravity column to the frame - command: equalDOF retainedNode constrainedNode dof
equalDOF  8 18 1
equalDOF 12 19 1
equalDOF 16 20 1

# Define loads for Gravity Analysis
# ---------------------------------

#create a Linear TimeSeries (load factor varies linearly with time): command timeSeries Linear $tag
timeSeries Linear 1

# Create a Plain load pattern with a linear TimeSeries: 
#  command pattern Plain $tag $timeSeriesTag { $loads }
pattern Plain 1 1 {
    eleLoad -ele 13 14 15 -type -beamUniform -$w1
    eleLoad -ele 16 17 18 -type -beamUniform -$w2
    eleLoad -ele 19 20 21 -type -beamUniform -$w3
    load 18 0.0 -$P1 0.0
    load 19 0.0 -$P2 0.0
    load 20 0.0 -$P3 0.0
}

# ---------------------------------
# Create Analysis for Gravity Loads
# ---------------------------------

# Create the system of equation, a SPD using a band storage scheme
system BandSPD

# Create the DOF numberer, the reverse Cuthill-McKee algorithm
numberer RCM

# Create the constraint handler, a Plain handler is used as homo constraints
constraints Plain

# Create the integration scheme, the LoadControl scheme using steps of 1.0
integrator LoadControl 1.0

# Create the solution algorithm, a Linear algorithm is created
test NormDispIncr 1.0e-10 6
algorithm Newton



# create the analysis object 
analysis Static 


# ---------------------------------
# Perform Gravity Analysis
# ---------------------------------

analyze 1

# ---------------------------------
# Check Equilibrium
# ---------------------------------

# invoke command to determine nodal reactions 
reactions

set node1Rxn [nodeReaction 1]; # nodeReaction command returns nodal reactions for specified node in a list
set node2Rxn [nodeReaction 2]
set node3Rxn [nodeReaction 3]
set node4Rxn [nodeReaction 4]
set node17Rxn [nodeReaction 17]

set inputedFy  [expr -($frameFrac+$gravFrac)*($Load1+$Load2+$Load3)]; # loads added in negative Fy direction
set computedFx [expr [lindex $node1Rxn 0]+[lindex $node2Rxn 0]+[lindex $node3Rxn 0]+[lindex $node4Rxn 0]+[lindex $node17Rxn 0]]
set computedFy [expr [lindex $node1Rxn 1]+[lindex $node2Rxn 1]+[lindex $node3Rxn 1]+[lindex $node4Rxn 1]+[lindex $node17Rxn 1]]

puts "\nEqilibrium Check After Gravity:"
puts "SumX: Inputed: 0.0 + Computed: $computedFx = [expr 0.0+$computedFx]"
puts "SumY: Inputed: $inputedFy + Computed: $computedFy = [expr $inputedFy+$computedFy]"

# ---------------------------------
# Lateral Load
# ---------------------------------

# set gravity loads constant and time in domain to 0.0
loadConst -time 0.0

timeSeries Linear 2
pattern Plain 2 2 {
    load 13 220.0 0.0 0.0
    load  9 180.0 0.0 0.0
    load  5  90.0 0.0 0.0
}

# ---------------------------------
# Create Recorder
# ---------------------------------

recorder Element -file EleForces.out -ele 1 4 7 10 forces
recorder Node -file RoofDisp.out -time -node 16 -dof 1 disp
recorder Node -file BaseShear.out -time -node 1 2 3 4 17 -dof 1 reaction

# ---------------------------------
# Perform Pushover Analysis
# ---------------------------------

# change the integrator to displacement control, roof node 16 dof 1 in increments of dU
set dU 0.1
integrator DisplacementControl 16 1 $dU

# perform analysis steps until the roof drift reaches the target drift
set H 486.0;          # building height
set targetDrift 2.0;  # target roof drift in %
set roofDrift 0.0
set ok 0
while {$ok == 0 && $roofDrift < $targetDrift} {
    set ok [analyze 1]
    set roofDrift [expr [nodeDisp 16 1]/$H*100.0]
}

if {$ok != 0} {
    puts "\nPushover Analysis FAILED at roof drift [format %.4f $roofDrift] %"
} else {
    puts "\nPushover Analysis Completed: roof drift [format %.4f $roofDrift] %, load factor [format %.4f [getLoadFactor 2]]"
}

# ---------------------------------
# Check Equilibrium
# ---------------------------------

reactions

set node1Rxn [nodeReaction 1]; # nodeReaction command returns nodal reactions for specified node in a list
set node2Rxn [nodeReaction 2]
set node3Rxn [nodeReaction 3]
set node4Rxn [nodeReaction 4]
set node17Rxn [nodeReaction 17]

set inputedFx  [expr [getLoadFactor 2]*(220.0+180.0+90.0)]; # reference lateral loads times load factor
set computedFx [expr [lindex $node1Rxn 0]+[lindex $node2Rxn 0]+[lindex $node3Rxn 0]+[lindex $node4Rxn 0]+[lindex $node17Rxn 0]]
set computedFy [expr [lindex $node1Rxn 1]+[lindex $node2Rxn 1]+[lindex $node3Rxn 1]+[lindex $node4Rxn 1]+[lindex $node17Rxn 1]]

puts "\nEqilibrium Check After Pushover:"
puts "SumX: Inputed: $inputedFx + Computed: $computedFx = [expr $inputedFx+$computedFx]"
puts "SumY: Inputed: $inputedFy + Computed: $computedFy = [expr $inputedFy+$computedFy]"

# print ele information for columns at base
print ele 1 4 7 10


exit