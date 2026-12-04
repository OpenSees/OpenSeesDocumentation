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
# ---> Basic units are kN and m   (unless specified)      #
#                                                         #
###########################################################

wipe

#-----------------------------------------------------------------------------------------
#  1. INPUT: CHANGE THESE TO MODEL A DIFFERENT SITE
#-----------------------------------------------------------------------------------------

# grade of slope (%), the slope is in the z direction (shaking is in the x direction)
set grade      2.0

# layer thicknesses (m), listed from the base of the column up:
#   layer 1 = dense sand, layer 2 = saturated loose sand, layer 3 = moist loose sand.
# The water table is at the bottom of layer 3, i.e. layer 3 is the crust above the water table.
set layerThick {20.0 8.0 2.0}

# target element height (m); each layer is divided into equal elements close to this size
set eleSize    0.5

# plan dimensions of the soil column (m), in x and in z
set colWidth   2.0

# input motion: velocity time history file, its time step (s) and number of points
set velocityFile yerbaNSvelocity.out
set motionDT     0.005
set motionSteps  7990

#-----------------------------------------------------------------------------------------
#  2. MESH GEOMETRY
#-----------------------------------------------------------------------------------------

# The column is a stack of 8-node bricks. Starting at the base, step up through the layers,
# recording the elevation (y) of every level of nodes and the layer of each element.
set levelY   {0.0}
set eleLayer {}
set yBase    0.0
set layer    0
foreach thick $layerThick {
    incr layer
    set nEle [expr max(1, round($thick/$eleSize))]
    set dy   [expr $thick/$nEle]
    for {set k 1} {$k <= $nEle} {incr k} {
        lappend levelY [expr $yBase + $k*$dy]
        lappend eleLayer $layer
    }
    set yBase [expr $yBase + $thick]
}
set soilThick  $yBase
set waterTable [lindex $layerThick end]
set numLayers  [llength $layerThick]
set nElemT     [llength $eleLayer]
set nLevels    [llength $levelY]
set nNodeT     [expr 4*$nLevels]
puts "soil thickness: $soilThick m, $nElemT elements, $nNodeT soil nodes"

#-----------------------------------------------------------------------------------------
#  3. NODES, FIXITIES AND PERIODIC BOUNDARY CONDITIONS
#-----------------------------------------------------------------------------------------

# Every node has 4 DOF: ux, uy, uz and the pore pressure p. Each level has four nodes,
# numbered 4L-3 to 4L for level L, at the corners (0,0), (0,W), (W,W) and (W,0) in (x,z).
model BasicBuilder -ndm 3 -ndf 4

for {set L 1} {$L <= $nLevels} {incr L} {
    set y [lindex $levelY [expr $L-1]]
    set n [expr 4*$L-3]
    foreach nodeTag [list $n [expr $n+1] [expr $n+2] [expr $n+3]] \
            x [list 0.0 0.0 $colWidth $colWidth] z [list 0.0 $colWidth $colWidth 0.0] {
        node $nodeTag $x $y $z

        # pore pressure is zero (drained) above the water table
        if {$y >= $soilThick - $waterTable - 1.0e-6} {
            fix $nodeTag 0 0 0 1
        }
    }
}

# base of the column: fixed vertically and in z, free to move in x (the dashpot direction)
for {set i 1} {$i <= 4} {incr i} {
    fix $i  0 1 1 0
}
equalDOF 1 2  1
equalDOF 1 3  1
equalDOF 1 4  1

# periodic boundary: the four nodes of every other level move together
for {set L 2} {$L <= $nLevels} {incr L} {
    set n [expr 4*$L-3]
    equalDOF $n [expr $n+1]  1 2 3
    equalDOF $n [expr $n+2]  1 2 3
    equalDOF $n [expr $n+3]  1 2 3
}
puts "Finished creating nodes and boundary conditions..."

#-----------------------------------------------------------------------------------------
#  4. SOIL MATERIALS
#-----------------------------------------------------------------------------------------

# body force accelerations: gravity has components in y and, because of the slope, in z
set g     -9.81
set slope [expr atan($grade/100.0)]
set xWgt  0.0
set yWgt  [expr $g*cos($slope)]
set zWgt  [expr $g*sin($slope)]

# layer 1: dense sand
nDMaterial PressureDependMultiYield02 1 3 2.45 1.3e5 2.6e5 39 0.1 \
                                      101.0 0.5 26 0.010 0.0 0.35 \
                                      0.0 20 5.0 3.0 1.0 \
                                      0.0 0.47 0.9 0.02 0.7 101.0
# layer 2: saturated loose sand
nDMaterial PressureDependMultiYield02 2 3 2.24 9.0e4 2.2e5 32 0.1 \
                                      101.0 0.5 26 0.067 0.23 0.06 \
                                      0.27 20 5.0 3.0 1.0 \
                                      0.0 0.77 0.9 0.02 0.7 101.0
# layer 3: moist loose sand
nDMaterial PressureDependMultiYield02 3 3 1.8 9.0e4 2.2e5 32 0.1 \
                                      101.0 0.5 26 0.067 0.23 0.06 \
                                      0.27 20 5.0 3.0 1.0 \
                                      0.0 0.77 0.9 0.02 0.7 101.0

# fluid bulk modulus (kPa), permeability (m/s) and void ratio of each layer
set uBulk {2.2e6  2.2e6  2.2e6}
set perm  {1.0e-2 1.0e-5 1.0e-2}
set eVoid {0.47   0.77   0.77}

#-----------------------------------------------------------------------------------------
#  5. SOIL ELEMENTS
#-----------------------------------------------------------------------------------------

# Element j connects the four nodes of level j (bottom face) to the four of level j+1 (top).
set alpha 1.5e-6
for {set j 1} {$j <= $nElemT} {incr j 1} {
    set layer [lindex $eleLayer [expr $j-1]]
    set n1    [expr 4*$j-3]
    set nodes [list $n1 [expr $n1+1] [expr $n1+2] [expr $n1+3] \
                    [expr $n1+4] [expr $n1+5] [expr $n1+6] [expr $n1+7]]

    # permeabilities are set to 1.0 m/s for the gravity analysis and updated afterwards
    eval element SSPbrickUP $j $nodes $layer [lindex $uBulk [expr $layer-1]] 1.0 \
                            1.0 1.0 1.0 [lindex $eVoid [expr $layer-1]] $alpha $xWgt $yWgt $zWgt
}
puts "Finished creating soil elements..."

# write the coordinates of the soil nodes for plotResults.py
set f [open nodes.out w]
foreach n [getNodeTags] { puts $f "$n [nodeCoord $n]" }
close $f

#-----------------------------------------------------------------------------------------
#  6. LYSMER DASHPOTS AT THE BASE
#-----------------------------------------------------------------------------------------

model BasicBuilder -ndm 3 -ndf 3

set rockVS   700.0
set rockDen  2.5
set dashpotC [expr $rockVS*$rockDen*$colWidth*$colWidth]

set dashF [expr $nNodeT+1]
set dashX [expr $nNodeT+2]
set dashZ [expr $nNodeT+3]
node $dashF  0.0 0.0 0.0
node $dashX  0.0 0.0 0.0
node $dashZ  0.0 0.0 0.0
fix  $dashF  1 1 1
fix  $dashX  0 1 1
fix  $dashZ  1 1 0
equalDOF 1 $dashX  1
equalDOF 1 $dashZ  3

uniaxialMaterial Viscous [expr $numLayers+1] $dashpotC 1
element zeroLength [expr $nElemT+1]  $dashF $dashX -mat [expr $numLayers+1] -dir 1
element zeroLength [expr $nElemT+2]  $dashF $dashZ -mat [expr $numLayers+1] -dir 3
puts "Finished creating dashpots..."

#-----------------------------------------------------------------------------------------
#  7. GRAVITY ANALYSIS
#-----------------------------------------------------------------------------------------

model BasicBuilder -ndm 3 -ndf 4

recorder Node -file Gdisplacement.out -time -nodeRange 1 $nNodeT -dof 1 2 3 disp
recorder Node -file GporePressure.out -time -nodeRange 1 $nNodeT -dof 4 vel
recorder Element -file Gstress.out -time -eleRange 1 $nElemT stress

# Newmark parameters
set gamma  0.5
set beta   0.25

# elastic gravity analysis
for {set i 1} {$i <= $numLayers} {incr i} {
    updateMaterialStage -material $i -stage 0
}

constraints Penalty 1.e14 1.e14
test        NormDispIncr 1e-5 30 1
algorithm   Newton
numberer    Plain
system      SparseGeneral
integrator  Newmark $gamma $beta
analysis    Transient

set startT  [clock seconds]
analyze     20 5.0e2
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

for {set j 1} {$j <= $nElemT} {incr j 1} {
    set k [lindex $perm [expr [lindex $eleLayer [expr $j-1]]-1]]
    setParameter -val $k -ele $j xPerm
    setParameter -val $k -ele $j yPerm
    setParameter -val $k -ele $j zPerm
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
recorder Node -file displacement.out -time -dT $recDT -nodeRange 1 $nNodeT -dof 1 2 3 disp
recorder Node -file acceleration.out -time -dT $recDT -nodeRange 1 $nNodeT -dof 1 2 3 accel
recorder Node -file porePressure.out -time -dT $recDT -nodeRange 1 $nNodeT -dof 4 vel
recorder Element -file stress.out -time -dT $recDT -eleRange 1 $nElemT stress
recorder Element -file strain.out -time -dT $recDT -eleRange 1 $nElemT strain

# the motion is applied as a force in x at the base: dashpot coefficient x input velocity
timeSeries Path 1 -dt $motionDT -filePath $velocityFile -factor $dashpotC
pattern Plain 10 1 {
    load 1  1.0 0.0 0.0 0.0
}

constraints Penalty 1.e14 1.e14
test        NormDispIncr 1.0e-3 55 1
algorithm   KrylovNewton
numberer    Plain
system      SparseGeneral
integrator  Newmark $gamma $beta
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
