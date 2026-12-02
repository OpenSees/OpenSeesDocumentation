# OpenSees -- Open System for Earthquake Engineering Simulation
# Pacific Earthquake Engineering Research Center
# http://opensees.berkeley.edu/
#
# Basic Elastic Frame
# ----------------------
#  2d Elastic Beam Column Elements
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
set record IELC180;  # ElCentro Motion
set zeta 0.02;       # 2% damping
set modeI 1;         # first mode damping pinned to (mode 1)
set modeJ 3;         # second mode damping pinned to (mode 3)

# set floor masses
set m1  [expr $Load1/(4*$g)]; # 4 nodes per floor
set m2  [expr $Load2/(4*$g)]
set m3  [expr $Load3/(4*$g)]

# set floor distributed loads
set w1  [expr $Load1/(90*$ft)];   # frame 90 ft long
set w2  [expr $Load2/(90*$ft)]
set w3  [expr $Load3/(90*$ft)]

# ------------------------------
# Start of model generation
# ------------------------------

# Remove existing model
wipe

# Create ModelBuilder (with two-dimensions and 3 DOF/node)
model BasicBuilder -ndm 2 -ndf 3

# Create nodes
# ------------

# Create nodes & add to Domain - command: node nodeId xCrd yCrd <-mass $massX $massY $massRz>
# NOTE: mass is optional
node 1     0.0   0.0
node 2   360.0   0.0
node 3   720.0   0.0
node 4  1080.0   0.0
node 5    0.0  162.0 -mass $m1 $m1 0.0
node 6  360.0  162.0 -mass $m1 $m1 0.0
node 7  720.0  162.0 -mass $m1 $m1 0.0
node 8 1080.0  162.0 -mass $m1 $m1 0.0
node 9     0.0 324.0 -mass $m2 $m2 0.0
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

# Define elements
# Create elastic beam-column - command: element elasticBeamColumn eleID node1 node2 A E Iz geomTransfTag

# Define the Columns
element elasticBeamColumn  1  1  5 75.6 29000.0 3400.0 2; # W14X257
element elasticBeamColumn  2  5  9 75.6 29000.0 3400.0 2; # W14X257
element elasticBeamColumn  3  9 13 75.6 29000.0 3400.0 2; # W14X257
element elasticBeamColumn  4  2  6 91.4 29000.0 4330.0 2; # W14X311
element elasticBeamColumn  5  6 10 91.4 29000.0 4330.0 2; # W14X311
element elasticBeamColumn  6 10 14 91.4 29000.0 4330.0 2; # W14X311
element elasticBeamColumn  7  3  7 91.4 29000.0 4330.0 2; # W14X311
element elasticBeamColumn  8  7 11 91.4 29000.0 4330.0 2; # W14X311
element elasticBeamColumn  9 11 15 91.4 29000.0 4330.0 2; # W14X311
element elasticBeamColumn 10  4  8 75.6 29000.0 3400.0 2; # W14X257
element elasticBeamColumn 11  8 12 75.6 29000.0 3400.0 2; # W14X257
element elasticBeamColumn 12 12 16 75.6 29000.0 3400.0 2; # W14X257

# Define the Beams
element elasticBeamColumn 13  5  6 34.7 29000.0 5900.0 1; # W33X118
element elasticBeamColumn 14  6  7 34.7 29000.0 5900.0 1; # W33X118
element elasticBeamColumn 15  7  8 34.7 29000.0 5900.0 1; # W33X118
element elasticBeamColumn 16  9 10 34.2 29000.0 4930.0 1; # W30X116
element elasticBeamColumn 17 10 11 34.2 29000.0 4930.0 1; # W30X116
element elasticBeamColumn 18 11 12 34.2 29000.0 4930.0 1; # W30X116
element elasticBeamColumn 19 13 14 20.1 29000.0 1830.0 1; # W24X68
element elasticBeamColumn 20 14 15 20.1 29000.0 1830.0 1; # W24X68
element elasticBeamColumn 21 15 16 20.1 29000.0 1830.0 1; # W24X68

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

