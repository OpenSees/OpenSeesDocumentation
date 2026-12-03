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
# ---> Basic units are kN and m   (unless specified)      #
#                                                         #
###########################################################

wipe

#-----------------------------------------------------------------------------------------
#  1. INPUT: CHANGE THESE TO MODEL A DIFFERENT SITE
#-----------------------------------------------------------------------------------------

# grade of slope (%), set to 0.0 for level ground
set grade      2.0

# layer thicknesses (m), listed from the base of the column up:
#   layer 1 = dense sand, layer 2 = saturated loose sand, layer 3 = dry loose sand.
# The water table is at the bottom of layer 3, i.e. layer 3 is the dry crust.
set layerThick {20.0 8.0 2.0}

# target element height (m); each layer is divided into equal elements close to this size
set eleSize    0.5

# width of the soil column (m)
set colWidth   2.0

# input motion: velocity time history file, its time step (s) and number of points
set velocityFile velocityHistory.out
set motionDT     0.005
set motionSteps  7990

#-----------------------------------------------------------------------------------------
#  2. MESH GEOMETRY
#-----------------------------------------------------------------------------------------

# Each 9-node element spans three rows of nodes. Starting at the base, step up through
# the layers, recording the elevation of every row of nodes and the layer of each element.
set rowY     {0.0}
set eleLayer {}
set yBase    0.0
set layer    0
foreach thick $layerThick {
    incr layer
    set nEle [expr max(1, round($thick/$eleSize))]
    set dy   [expr $thick/$nEle]
    for {set k 1} {$k <= $nEle} {incr k} {
        lappend rowY [expr $yBase + ($k-0.5)*$dy]
        lappend rowY [expr $yBase + $k*$dy]
        lappend eleLayer $layer
    }
    set yBase [expr $yBase + $thick]
}
set soilThick  $yBase
set waterTable [lindex $layerThick end]
set numLayers  [llength $layerThick]
set nElemT     [llength $eleLayer]
set nRows      [llength $rowY]
puts "soil thickness: $soilThick m, $nElemT elements, [expr 3*$nRows] soil nodes"

#-----------------------------------------------------------------------------------------
#  3. NODES, FIXITIES AND PERIODIC BOUNDARY CONDITIONS
#-----------------------------------------------------------------------------------------

# Nodes are numbered row by row, three to a row: node 3r-2 on the left side, 3r-1 in the
# center and 3r on the right side of row r. Corner nodes of the elements (every other row,
# on the sides) carry pore pressure and have 3 DOF; all other nodes have 2 DOF.

# corner nodes (ux, uy, p)
model BasicBuilder -ndm 2 -ndf 3
set cornerNodes {}
set meshFile [open cornerNodes.out w]
for {set r 1} {$r <= $nRows} {incr r 2} {
    set y [lindex $rowY [expr $r-1]]
    foreach nodeTag [list [expr 3*$r-2] [expr 3*$r]] x [list 0.0 $colWidth] {
        node $nodeTag $x $y
        lappend cornerNodes $nodeTag
        puts $meshFile "$nodeTag $x $y"

        # pore pressure is zero (drained) above the water table
        if {$y >= $soilThick - $waterTable - 1.0e-6} {
            fix $nodeTag 0 0 1
        }
    }
}
close $meshFile

# remaining nodes (ux, uy)
model BasicBuilder -ndm 2 -ndf 2
for {set r 1} {$r <= $nRows} {incr r 1} {
    set y [lindex $rowY [expr $r-1]]
    node [expr 3*$r-1] [expr $colWidth/2.0] $y
    if {$r % 2 == 0} {
        node [expr 3*$r-2] 0.0       $y
        node [expr 3*$r]   $colWidth $y
    }
}

# base of the column is fixed vertically
fix 1  0 1 0
fix 2  0 1
fix 3  0 1 0

# periodic boundary: all nodes at the same elevation move together
for {set r 1} {$r <= $nRows} {incr r 1} {
    equalDOF [expr 3*$r-2] [expr 3*$r-1]  1 2
    equalDOF [expr 3*$r-2] [expr 3*$r]    1 2
}
puts "Finished creating nodes and boundary conditions..."

#-----------------------------------------------------------------------------------------
#  4. SOIL MATERIALS
#-----------------------------------------------------------------------------------------

# body force accelerations: components of gravity parallel and normal to the slope
set g     -9.81
set slope [expr atan($grade/100.0)]
set xWgt  [expr $g*sin($slope)]
set yWgt  [expr $g*cos($slope)]

# layer 1: dense sand
nDMaterial PressureDependMultiYield02 1 2 2.45 1.3e5 2.6e5 39 0.1 \
                                      101.0 0.5 26 0.010 0.0 0.35 \
                                      0.0 20 5.0 3.0 1.0 \
                                      0.0 0.47 0.9 0.02 0.7 101.0
# layer 2: saturated loose sand
nDMaterial PressureDependMultiYield02 2 2 2.24 9.0e4 2.2e5 32 0.1 \
                                      101.0 0.5 26 0.067 0.23 0.06 \
                                      0.27 20 5.0 3.0 1.0 \
                                      0.0 0.77 0.9 0.02 0.7 101.0
# layer 3: dry loose sand
nDMaterial PressureDependMultiYield02 3 2 1.8 9.0e4 2.2e5 32 0.1 \
                                      101.0 0.5 26 0.067 0.23 0.06 \
                                      0.27 20 5.0 3.0 1.0 \
                                      0.0 0.77 0.9 0.02 0.7 101.0

# undrained bulk modulus (kPa) and permeability (m/s) of each layer
set uBulk {6.88e6 5.06e6 5.0e-6}
set perm  {1.0e-4 1.0e-4 1.0e-4}

#-----------------------------------------------------------------------------------------
#  5. SOIL ELEMENTS
#-----------------------------------------------------------------------------------------

set meshFile [open elements.out w]
for {set j 1} {$j <= $nElemT} {incr j 1} {
    set layer [lindex $eleLayer [expr $j-1]]

    # node numbers: 4 corners counter-clockwise, then 4 mid-side nodes, then the center
    set n1  [expr 6*$j - 5]
    set nodes [list $n1 [expr $n1+2] [expr $n1+8] [expr $n1+6] \
                    [expr $n1+1] [expr $n1+5] [expr $n1+7] [expr $n1+3] [expr $n1+4]]

    # permeabilities are set to 1.0 m/s for the gravity analysis and updated afterwards
    eval element 9_4_QuadUP $j $nodes 1.0 $layer [lindex $uBulk [expr $layer-1]] \
                            1.0 1.0 1.0 $xWgt $yWgt
    puts $meshFile "$j [lindex $rowY [expr 2*$j-1]] $layer"
}
close $meshFile
puts "Finished creating soil elements..."

#-----------------------------------------------------------------------------------------
#  6. LYSMER DASHPOT AT THE BASE
#-----------------------------------------------------------------------------------------

set rockVS   700.0
set rockDen  2.5
set dashpotC [expr $rockVS*$rockDen*$colWidth]

set dashF [expr 3*$nRows+1]
set dashS [expr 3*$nRows+2]
node $dashF  0.0 0.0
node $dashS  0.0 0.0
fix  $dashF  1 1
fix  $dashS  0 1
equalDOF 1 $dashS  1

uniaxialMaterial Viscous [expr $numLayers+1] $dashpotC 1
element zeroLength [expr $nElemT+1]  $dashF $dashS -mat [expr $numLayers+1]  -dir 1
puts "Finished creating dashpot..."

#-----------------------------------------------------------------------------------------
#  7. GRAVITY ANALYSIS
#-----------------------------------------------------------------------------------------

eval "recorder Node -file Gdisplacement.out -time -node $cornerNodes -dof 1 2 disp"
eval "recorder Node -file GporePressure.out -time -node $cornerNodes -dof 3 vel"
recorder Element -file Gstress.out -time -eleRange 1 $nElemT material 9 stress

# Newmark parameters
set gamma  0.5
set beta   0.25

# elastic gravity analysis
for {set i 1} {$i <= $numLayers} {incr i} {
    updateMaterialStage -material $i -stage 0
}

constraints Penalty 1.e14 1.e14
test        NormDispIncr 1e-4 35 1
algorithm   KrylovNewton
numberer    RCM
system      ProfileSPD
integrator  Newmark $gamma $beta
analysis    Transient

set startT  [clock seconds]
analyze     10 5.0e2
puts "Finished with elastic gravity analysis..."

# plastic gravity analysis
for {set i 1} {$i <= $numLayers} {incr i} {
    updateMaterialStage -material $i -stage 1
}
analyze     40 5.0e-2
puts "Finished with plastic gravity analysis..."

#-----------------------------------------------------------------------------------------
#  8. UPDATE THE PERMEABILITIES FOR THE DYNAMIC ANALYSIS
#-----------------------------------------------------------------------------------------

# parameter tags start at 10001, above the other tags used in the model
for {set j 1} {$j <= $nElemT} {incr j 1} {
    set k [lindex $perm [expr [lindex $eleLayer [expr $j-1]]-1]]
    parameter [expr 10000+2*$j-1] element $j vPerm
    parameter [expr 10000+2*$j]   element $j hPerm
    updateParameter [expr 10000+2*$j-1] $k
    updateParameter [expr 10000+2*$j]   $k
}
puts "Finished updating permeabilities..."

#-----------------------------------------------------------------------------------------
#  9. DYNAMIC ANALYSIS
#-----------------------------------------------------------------------------------------

# reset time and analysis, create the recorders for the dynamic analysis
setTime 0.0
wipeAnalysis
remove recorders

set recDT [expr 10*$motionDT]
eval "recorder Node -file displacement.out -time -dT $recDT -node $cornerNodes -dof 1 2 disp"
eval "recorder Node -file acceleration.out -time -dT $recDT -node $cornerNodes -dof 1 2 accel"
eval "recorder Node -file porePressure.out -time -dT $recDT -node $cornerNodes -dof 3 vel"
recorder Element -file stress.out -time -dT $recDT -eleRange 1 $nElemT material 9 stress
recorder Element -file strain.out -time -dT $recDT -eleRange 1 $nElemT material 9 strain

# the motion is applied as a force at the base: dashpot coefficient x input velocity
model BasicBuilder -ndm 2 -ndf 3
timeSeries Path 1 -dt $motionDT -filePath $velocityFile -factor $dashpotC
pattern Plain 10 1 {
    load 1  1.0 0.0 0.0
}

# Rayleigh damping: 2% at 0.2 Hz and 20 Hz
set pi     [expr acos(-1.0)]
set damp   0.02
set omega1 [expr 2*$pi*0.2]
set omega2 [expr 2*$pi*20]
set a0     [expr 2*$damp*$omega1*$omega2/($omega1 + $omega2)]
set a1     [expr 2*$damp/($omega1 + $omega2)]

constraints Penalty 1.e16 1.e16
test        NormDispIncr 1.0e-3 35 1
algorithm   KrylovNewton
numberer    RCM
system      ProfileSPD
integrator  Newmark $gamma $beta
rayleigh    $a0 $a1 0.0 0.0
analysis    Transient

set dT     $motionDT
set nSteps $motionSteps
set ok [analyze $nSteps $dT]

# if the analysis fails, continue to the end of the motion with smaller time steps
set tFinal [expr $nSteps*$dT]
foreach factor {2 4} {
    if {$ok == 0} break
    set dTsub [expr $dT/$factor]
    puts "did not converge at time [getTime], continuing with dT = $dTsub"
    set ok [analyze [expr int(round(($tFinal - [getTime])/$dTsub))] $dTsub]
}

set endT [clock seconds]
puts "Finished with dynamic analysis..."
puts "Analysis execution time: [expr $endT-$startT] seconds"

wipe
