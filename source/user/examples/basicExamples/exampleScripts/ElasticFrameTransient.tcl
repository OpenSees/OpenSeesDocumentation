# OpenSees -- Open System for Earthquake Engineering Simulation
# Pacific Earthquake Engineering Research Center
# http://opensees.berkeley.edu/
#
# Basic Elastic Frame
# ----------------------
#  2d Force-Based Beam Column Elements with Fiber Sections of an Elastic Material
#  Gravity (Leaning) Column for PDelta Effects
#  Dynamic Analysis given elCentro data using UniformExcitation

# Units: kips, in, sec
# Written: fmk
# Date: January 2011

#
# set some parameters
#

set PI  [expr 2.0 * asin(1.0)]
set g   386.4
set ft  12.0
set Load1 1185.0
set Load2 1185.0
set Load3  970.0
set numOrthogBays 4; # bays in orthogonal direction, the frame is on the building perimeter
set record IELC180;  # ElCentro Motion
set zeta 0.02;       # 2% damping
set modeI 1;         # first mode damping pinned to (mode 1)
set modeJ 3;         # second mode damping pinned to (mode 3)

# set floor masses: frame is 1 of 2 lateral frames so carries half the floor mass
set m1  [expr 0.5*$Load1/(4*$g)]; # 4 nodes per floor
set m2  [expr 0.5*$Load2/(4*$g)]
set m3  [expr 0.5*$Load3/(4*$g)]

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

# Create ModelBuilder (with two-dimensions and 3 DOF/node)
model BasicBuilder -ndm 2 -ndf 3

# Create nodes & add to Domain - command: node nodeId xCrd yCrd <-mass $massX $massY $massRz>
# NOTE: mass is optional
node  1    0.0   0.0
node  2  360.0   0.0
node  3  720.0   0.0
node  4 1080.0   0.0
node  5    0.0 162.0 -mass $m1 $m1 0.0
node  6  360.0 162.0 -mass $m1 $m1 0.0
node  7  720.0 162.0 -mass $m1 $m1 0.0
node  8 1080.0 162.0 -mass $m1 $m1 0.0
node  9    0.0 324.0 -mass $m2 $m2 0.0
node 10  360.0 324.0 -mass $m2 $m2 0.0
node 11  720.0 324.0 -mass $m2 $m2 0.0
node 12 1080.0 324.0 -mass $m2 $m2 0.0
node 13    0.0 486.0 -mass $m3 $m3 0.0
node 14  360.0 486.0 -mass $m3 $m3 0.0
node 15  720.0 486.0 -mass $m3 $m3 0.0
node 16 1080.0 486.0 -mass $m3 $m3 0.0

# Set the boundary conditions - command: fix nodeID xRestrnt? yRestrnt? rZRestrnt?
fix 1 1 1 1
fix 2 1 1 1
fix 3 1 1 1
fix 4 1 1 1

# Define geometric transformations for beam-column elements
geomTransf Linear 1; # beams
geomTransf PDelta 2; # columns

# Define the material - command: uniaxialMaterial Elastic matTag E
set E 29000.0
uniaxialMaterial Elastic 1 $E

# Define a procedure to create a fiber section for a wide flange (W) shape:
#   the flanges are created with patch rect commands, nff fibers through the thickness
#   the web is created with nfw individual fiber commands
#   the local y axis is in the direction of the depth d, z in the direction of the width bf
#   in 2d there is only bending about the z-z axis, so the z location of a fiber does not
#   matter and fibers are only needed at z = 0: one fiber across the width of each flange
proc WSection2D {secTag matTag d bf tf tw nff nfw} {
    set y1 [expr $d/2.0];     # y of the outside of the flanges
    set y2 [expr $y1 - $tf];  # y of the inside of the flanges
    set z1 [expr $bf/2.0]
    set hw [expr $d - 2.0*$tf]; # height of the web
    set Aw [expr $hw*$tw/$nfw]; # area of each web fiber
    section Fiber $secTag {
        # flanges - command: patch rect matTag numSubdivY numSubdivZ yI zI yJ zJ
        patch rect $matTag $nff 1 $y2 [expr -$z1] $y1 $z1
        patch rect $matTag $nff 1 [expr -$y1] [expr -$z1] [expr -$y2] $z1
        # web - command: fiber yLoc zLoc area matTag
        for {set i 0} {$i < $nfw} {incr i} {
            set y [expr -$y2 + ($i + 0.5)*$hw/$nfw]
            fiber $y 0.0 $Aw $matTag
        }
    }
}

# Define the fiber sections - command: WSection2D secTag matTag d bf tf tw nff nfw
WSection2D 1 1 16.4 16.0  1.89  1.18  4 8; # W14X257
WSection2D 2 1 17.1 16.2  2.26  1.41  4 8; # W14X311
WSection2D 3 1 32.9 11.5  0.740 0.550 4 8; # W33X118
WSection2D 4 1 30.0 10.5  0.850 0.565 4 8; # W30X116
WSection2D 5 1 23.7  8.97 0.585 0.415 4 8; # W24X68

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

# Create a Linear TimeSeries (load factor varies linearly with time): command timeSeries Linear $tag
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

# Create the convergence test and the solution algorithm, a Newton algorithm
test NormDispIncr 1.0e-10 6
algorithm Newton

# create the analysis object
analysis Static

# ---------------------------------
# Perform Gravity Analysis
# ---------------------------------

analyze 1

# ----------------------------------------------------
# set gravity loads constant and time in domain to 0.0
# ----------------------------------------------------

loadConst -time 0.0

# ----------------------------------
# Determine Rayleigh Damping Factors
# ----------------------------------

set eigenValues [eigen 5]
set lambdaI [lindex $eigenValues [expr {$modeI - 1}]]
set lambdaJ [lindex $eigenValues [expr {$modeJ - 1}]]
set wI [expr {sqrt($lambdaI)}]
set wJ [expr {sqrt($lambdaJ)}]
set denom [expr {$wI + $wJ}]
set alphaM [expr {$zeta * 2.0 * $wI * $wJ / $denom}]
set betaK  [expr {$zeta * 2.0 / $denom}]
rayleigh $alphaM 0.0 0.0 $betaK

puts "\nEigenvalues:"
set eigenValue1 [lindex $eigenValues 0]
puts "T[expr 0+1] = [expr 2*$PI/sqrt($eigenValue1)]"
set eigenValue2 [lindex $eigenValues 1]
puts "T[expr 1+1] = [expr 2*$PI/sqrt($eigenValue2)]"
set eigenValue3 [lindex $eigenValues 2]
puts "T[expr 2+1] = [expr 2*$PI/sqrt($eigenValue3)]"
set eigenValue4 [lindex $eigenValues 3]
puts "T[expr 3+1] = [expr 2*$PI/sqrt($eigenValue4)]"
set eigenValue5 [lindex $eigenValues 4]
puts "T[expr 4+1] = [expr 2*$PI/sqrt($eigenValue5)]"

#
# Define Dynamic Loads - Uniform Excitation
#

source ReadRecord.tcl
ReadRecord $record.AT2  $record.acc dT nPts

# the record is in units of g, so it is scaled by g to get in/sec^2
timeSeries Path 2 -filePath $record.acc -dt $dT -factor $g
pattern UniformExcitation  2 1 -accel 2


#
# create a recorder
#

recorder Node -time -file disp.out -node 13 9 5 1 -dof 1 2 3 disp
recorder Node -time -file relAccel.out -node 13 9 5 1 -dof 1 accel
recorder Node -time -file totalAccel.out -timeSeries 2 -node 13 9 5 1 -dof 1 accel

#
# Create the transient Analysis
#

# wipeAnalysis first as moving from static to transient
wipeAnalysis

system BandGeneral
constraints Plain
test NormUnbalance 1.0e-6  10
algorithm Newton
numberer RCM
integrator Newmark  0.5  0.25;  # Newmark average acceleration
analysis Transient

#
# Perform the Transient Analysis
#

# analyze one step at a time, keeping track of the peak roof displacement
set maxDisp 0.0
for {set i 0} {$i < $nPts} {incr i} {
    if {[analyze 1 $dT] != 0} {
        puts "analysis failed at time [getTime]"
        break
    }
    set u [expr {abs([nodeDisp 13 1])}]
    if {$u > $maxDisp} {
        set maxDisp $u
        set tMax [getTime]
    }
}

puts "\nPeak roof displacement: $maxDisp at time $tMax"

