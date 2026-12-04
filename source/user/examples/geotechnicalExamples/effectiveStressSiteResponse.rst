Effective Stress Site Response Analysis of a Layered Soil Column
----------------------------------------------------------------

Example prepared by: |chris| and |pedro|, University of Washington

Introduction
************

This example describes an effective stress site response analysis of a layered soil column. A single 2D column of soil elements, with periodic boundary conditions on its sides, is used to emulate a 1D analysis. Nine-node quadrilateral elements with displacement and pore pressure degrees-of-freedom (:ref:`NineFourNodeQuadUP`) model the soil, and a Lysmer-Kuhlemeyer [#Lysmer1969]_ dashpot at the base of the column accounts for the finite rigidity of the underlying elastic half-space. Background on site response analysis can be found in Kramer [#Kramer1996]_.

.. list-table::
   :header-rows: 1
   :widths: 40 30 30

   * - Purpose
     - Tcl
     - Python
   * - Main input file
     - :download:`freeFieldEffective.tcl <exampleScripts/effectiveStressSiteResponse/freeFieldEffective.tcl>`
     - :download:`freeFieldEffective.py <exampleScripts/effectiveStressSiteResponse/freeFieldEffective.py>`
   * - Input velocity time history
     - :download:`velocityHistory.out <exampleScripts/effectiveStressSiteResponse/velocityHistory.out>`
     - :download:`velocityHistory.out <exampleScripts/effectiveStressSiteResponse/velocityHistory.out>`
   * - Plot the results
     -
     - :download:`plotResults.py <exampleScripts/effectiveStressSiteResponse/plotResults.py>`

To run the example, download the input file and the velocity time history into the same directory and run it, i.e. ``OpenSees freeFieldEffective.tcl`` or ``python freeFieldEffective.py``. The analysis takes about 30 seconds. The plotting script is not needed for the analysis; it shows how plots of the results can be made from the recorded output.

.. note::

   The original script was written for an older version of OpenSees and used GiD for post-processing. The scripts here have been restructured so that the site is easy to change: the slope, the layer thicknesses, the element size and the input motion are set at the top of the script, and the mesh is generated from them. The input motion is defined with a separate ``timeSeries Path`` command, only the stresses and strains at the element centers (Gauss point 9) are recorded, and the GiD and MATLAB post-processing have been replaced by ``plotResults.py``. These changes do not change the model. Because the nodes are created in a different order, the solver takes a slightly different path through the plastic gravity stage, and the results differ from the original script by less than 0.1%. The Tcl and Python scripts give identical results.

Model Description
*****************

.. figure:: figures/EffStressSiteModelMesh.png
   :align: center
   :figclass: align-center

   \(a) Layered soil profile with a 2% slope modeled by the example. (b) The finite element model: a single column of 60 9_4_QuadUP elements, each 2 m wide and 0.5 m high, with a Lysmer dashpot at the base. (c) Detail of the top two elements showing the node types and the periodic boundary conditions.

The soil profile, shown in the figure above, consists of a 10 m layer of loose sand (relative density of about 40%) over a 20 m layer of dense sand (relative density of about 75%). The profile is on a 2% slope and is underlain by an elastic half-space (bedrock). The water table is 2 m below the ground surface, so the loose sand is modeled with two materials: a 2 m dry crust and 8 m of saturated sand.

Many details of this analysis are the same as those of a total stress site response analysis. The differences are the elements used to model the soil, which have pore pressure degrees-of-freedom, and the constitutive model, :ref:`PressureDependentMultiYield02`, which captures the generation of excess pore pressure and liquefaction in the loose sand.

Input
=====

Everything needed to model a different site of the same type is set in the first section of the script. The layers are listed from the base of the column up. The top layer is the dry crust, so the water table is at the bottom of the top layer.

.. tabs::

   .. tab:: Tcl

      .. code-block:: tcl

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

   .. tab:: Python

      .. code-block:: python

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

For example, setting ``grade`` to 0.0 gives a level ground analysis, and setting ``layerThick`` to ``{15.0 6.0 3.0}`` gives a 24 m column with a 3 m dry crust and a 6 m liquefiable layer. The material properties of each layer are set in the materials section further down.

Mesh Geometry
=============

The column is one element wide. Each layer is divided into equal elements close to ``eleSize`` in height: with the default input there are 40 elements in the dense sand, 16 in the saturated loose sand, and 4 in the dry crust, for 60 elements in total.

Each 9-node element spans three rows of nodes. The script first steps up through the layers, recording the elevation of every row of nodes and the layer that each element belongs to.

.. tabs::

   .. tab:: Tcl

      .. code-block:: tcl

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

   .. tab:: Python

      .. code-block:: python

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

The nodes are then numbered row by row, three to a row: node 3r-2 on the left side, 3r-1 in the center, and 3r on the right side of row r. The 9_4_QuadUP element has nine nodes. Its four corner nodes have three degrees-of-freedom (two displacements and the pore pressure), while the other five nodes have only the two displacement degrees-of-freedom. The corner nodes, which are on the sides of the column in every other row, are therefore created first with ``-ndf 3``, and the remaining nodes afterwards with ``-ndf 2``.

.. tabs::

   .. tab:: Tcl

      .. code-block:: tcl

         # corner nodes (ux, uy, p)
         model BasicBuilder -ndm 2 -ndf 3
         set cornerNodes {}
         for {set r 1} {$r <= $nRows} {incr r 2} {
             set y [lindex $rowY [expr $r-1]]
             foreach nodeTag [list [expr 3*$r-2] [expr 3*$r]] x [list 0.0 $colWidth] {
                 node $nodeTag $x $y
                 lappend cornerNodes $nodeTag

                 # pore pressure is zero (drained) above the water table
                 if {$y >= $soilThick - $waterTable - 1.0e-6} {
                     fix $nodeTag 0 0 1
                 }
             }
         }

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

   .. tab:: Python

      .. code-block:: python

         # corner nodes (ux, uy, p)
         ops.model('BasicBuilder', '-ndm', 2, '-ndf', 3)
         cornerNodes = []
         for r in range(1, nRows + 1, 2):
             y = rowY[r - 1]
             for nodeTag, x in ((3 * r - 2, 0.0), (3 * r, colWidth)):
                 ops.node(nodeTag, x, y)
                 cornerNodes.append(nodeTag)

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

The list ``cornerNodes`` collects the corner nodes, which are the only nodes with a pore pressure degree-of-freedom, for the recorders. After the elements are created, the coordinates of these nodes are obtained from OpenSees with ``nodeCoord`` and written to ``cornerNodes.out``, in the order in which they are recorded, so that ``plotResults.py`` can find the depth of each recorded node:

.. tabs::

   .. tab:: Tcl

      .. code-block:: tcl

         # write the coordinates of the corner nodes, in the order they are recorded, for plotResults.py
         set f [open cornerNodes.out w]
         foreach n $cornerNodes { puts $f "$n [nodeCoord $n]" }
         close $f

   .. tab:: Python

      .. code-block:: python

         # write the coordinates of the corner nodes, in the order they are recorded, for plotResults.py
         with open('cornerNodes.out', 'w') as f:
             for n in cornerNodes:
                 print(n, *ops.nodeCoord(n), file=f)

Because the dynamic load is applied to a corner node (which has three degrees-of-freedom), the model builder is set back to ``-ndf 3`` before the load pattern is created.

Boundary Conditions
===================

The pore pressure degree-of-freedom is fixed (drained) at all corner nodes above the water table, as shown above. The nodes at the base of the column are fixed in the vertical direction only; their horizontal motion is controlled by the dashpot described below.

To make the column behave as a 1D soil column, all nodes at the same elevation are tied together in both displacement directions with :ref:`equalDOF`. This gives periodic boundary conditions. The pore pressure degrees-of-freedom are **not** tied together.

.. tabs::

   .. tab:: Tcl

      .. code-block:: tcl

         # base of the column is fixed vertically
         fix 1  0 1 0
         fix 2  0 1
         fix 3  0 1 0

         # periodic boundary: all nodes at the same elevation move together
         for {set r 1} {$r <= $nRows} {incr r 1} {
             equalDOF [expr 3*$r-2] [expr 3*$r-1]  1 2
             equalDOF [expr 3*$r-2] [expr 3*$r]    1 2
         }

   .. tab:: Python

      .. code-block:: python

         # base of the column is fixed vertically
         ops.fix(1, 0, 1, 0)
         ops.fix(2, 0, 1)
         ops.fix(3, 0, 1, 0)

         # periodic boundary: all nodes at the same elevation move together
         for r in range(1, nRows + 1):
             ops.equalDOF(3 * r - 2, 3 * r - 1, 1, 2)
             ops.equalDOF(3 * r - 2, 3 * r, 1, 2)

Soil Materials and Elements
===========================

Each layer is modeled with a :ref:`PressureDependentMultiYield02` material whose tag is the layer number. The material parameters follow the recommended values for loose sand (dry crust and saturated layer) and dense sand. Total (saturated) mass densities are used for the materials.

The elements are created with the following syntax:

.. code-block:: tcl

   element 9_4_QuadUP $eleTag $n1 ... $n9 $thick $matTag $uBulk $fMass $hPerm $vPerm $b1 $b2

A few of these arguments need some explanation:

* ``$b1`` and ``$b2`` are body force *accelerations*, not unit weights. For level ground they would be 0.0 and -9.81. For a slope they are the components of gravity parallel and perpendicular to the column, ``g sin(slope)`` and ``g cos(slope)``, which are computed from ``grade``.
* ``$uBulk`` is the undrained bulk modulus of the soil-fluid mixture, the bulk modulus of water (2.2e6 kPa) divided by the porosity. For the dry crust a very small value, 5e-6 kPa, is used.
* ``$fMass`` is the fluid mass density, 1.0 Mg/m\ :sup:`3`.
* ``$hPerm`` and ``$vPerm`` are the permeabilities. They are set to 1.0 m/s for the gravity analysis so that the hydrostatic pore pressures develop quickly, and are reset to their actual values (1.0e-4 m/s) after gravity.

.. tabs::

   .. tab:: Tcl

      .. code-block:: tcl

         # body force accelerations: components of gravity parallel and normal to the slope
         set g     -9.81
         set slope [expr atan($grade/100.0)]
         set xWgt  [expr $g*sin($slope)]
         set yWgt  [expr $g*cos($slope)]

         # layer 2: saturated loose sand
         nDMaterial PressureDependMultiYield02 2 2 2.24 9.0e4 2.2e5 32 0.1 101.0 0.5 26 0.067 0.23 0.06 0.27 20 5.0 3.0 1.0 0.0 0.77 0.9 0.02 0.7 101.0
         ...
         # undrained bulk modulus (kPa) and permeability (m/s) of each layer
         set uBulk {6.88e6 5.06e6 5.0e-6}
         set perm  {1.0e-4 1.0e-4 1.0e-4}

         for {set j 1} {$j <= $nElemT} {incr j 1} {
             set layer [lindex $eleLayer [expr $j-1]]

             # node numbers: 4 corners counter-clockwise, then 4 mid-side nodes, then the center
             set n1  [expr 6*$j - 5]
             set nodes [list $n1 [expr $n1+2] [expr $n1+8] [expr $n1+6] [expr $n1+1] [expr $n1+5] [expr $n1+7] [expr $n1+3] [expr $n1+4]]

             # permeabilities are set to 1.0 m/s for the gravity analysis and updated afterwards
             eval element 9_4_QuadUP $j $nodes 1.0 $layer [lindex $uBulk [expr $layer-1]] 1.0 1.0 1.0 $xWgt $yWgt
         }

   .. tab:: Python

      .. code-block:: python

         # body force accelerations: components of gravity parallel and normal to the slope
         g = -9.81
         slope = math.atan(grade / 100.0)
         xWgt = g * math.sin(slope)
         yWgt = g * math.cos(slope)

         # layer 2: saturated loose sand
         ops.nDMaterial('PressureDependMultiYield02', 2, 2, 2.24, 9.0e4, 2.2e5, 32, 0.1,
                        101.0, 0.5, 26, 0.067, 0.23, 0.06,
                        0.27, 20, 5.0, 3.0, 1.0,
                        0.0, 0.77, 0.9, 0.02, 0.7, 101.0)
         ...
         # undrained bulk modulus (kPa) and permeability (m/s) of each layer
         uBulk = [6.88e6, 5.06e6, 5.0e-6]
         perm = [1.0e-4, 1.0e-4, 1.0e-4]

         for j in range(1, nElemT + 1):
             layer = eleLayer[j - 1]

             # node numbers: 4 corners counter-clockwise, then 4 mid-side nodes, then the center
             n1 = 6 * j - 5
             nodes = [n1, n1 + 2, n1 + 8, n1 + 6, n1 + 1, n1 + 5, n1 + 7, n1 + 3, n1 + 4]

             # permeabilities are set to 1.0 m/s for the gravity analysis and updated afterwards
             ops.element('9_4_QuadUP', j, *nodes, 1.0, layer, uBulk[layer - 1],
                         1.0, 1.0, 1.0, xWgt, yWgt)

Lysmer Dashpot
==============

The base of the column is connected to a fixed node by a :ref:`zeroLength` element with a :ref:`Viscous` material. The dashpot coefficient is the product of the bedrock mass density (2.5 Mg/m\ :sup:`3`), the bedrock shear wave velocity (700 m/s), and the area of the base of the column (the column width times a unit thickness). The horizontal displacement of the free end of the dashpot is tied to the base node of the soil column.

.. tabs::

   .. tab:: Tcl

      .. code-block:: tcl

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

   .. tab:: Python

      .. code-block:: python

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

Analysis
********

The analysis is performed in two stages: gravity loading, followed by the dynamic analysis.

Gravity Analysis
================

The gravity analysis is itself performed in two steps. The materials are first set to behave elastically using :ref:`updateMaterialStage`, and the analysis is run with large time steps to obtain the initial stress state. The materials are then switched to elastoplastic behavior and the analysis continued. The :ref:`Penalty` constraint handler worked better than the transformation method for this model, and :ref:`KrylovNewton` ran more smoothly than Newton.

.. tabs::

   .. tab:: Tcl

      .. code-block:: tcl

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

         analyze     10 5.0e2

         # plastic gravity analysis
         for {set i 1} {$i <= $numLayers} {incr i} {
             updateMaterialStage -material $i -stage 1
         }
         analyze     40 5.0e-2

   .. tab:: Python

      .. code-block:: python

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

         ops.analyze(10, 5.0e2)

         # plastic gravity analysis
         for i in range(1, numLayers + 1):
             ops.updateMaterialStage('-material', i, '-stage', 1)
         ops.analyze(40, 5.0e-2)

Updating the Permeability
=========================

After gravity, the permeability of each element is reset to the value for its layer. This is done with the ``parameter`` and ``updateParameter`` commands: a parameter is defined for the ``vPerm`` and ``hPerm`` of each element, and the parameter is then updated to the new value. The parameter tags start at 10001 to keep them separate from the other tags in the model.

.. tabs::

   .. tab:: Tcl

      .. code-block:: tcl

         for {set j 1} {$j <= $nElemT} {incr j 1} {
             set k [lindex $perm [expr [lindex $eleLayer [expr $j-1]]-1]]
             parameter [expr 10000+2*$j-1] element $j vPerm
             parameter [expr 10000+2*$j]   element $j hPerm
             updateParameter [expr 10000+2*$j-1] $k
             updateParameter [expr 10000+2*$j]   $k
         }

   .. tab:: Python

      .. code-block:: python

         for j in range(1, nElemT + 1):
             k = perm[eleLayer[j - 1] - 1]
             ops.parameter(10000 + 2 * j - 1, 'element', j, 'vPerm')
             ops.parameter(10000 + 2 * j, 'element', j, 'hPerm')
             ops.updateParameter(10000 + 2 * j - 1, k)
             ops.updateParameter(10000 + 2 * j, k)

Dynamic Analysis
================

The time is reset to zero and new recorders are created before the dynamic analysis. The earthquake is applied as a horizontal force at the base of the column, proportional to the input velocity time history (the dashpot coefficient times the velocity), as described by Joyner and Chen [#Joyner1975]_. The velocity time history, ``velocityHistory.out``, was obtained by integrating the east-west component of the Gilroy No. 1 ground motion record; it has 7990 values at a time step of 0.005 s. Rayleigh damping of 2% is specified at 0.2 Hz and 20 Hz.

.. tabs::

   .. tab:: Tcl

      .. code-block:: tcl

         # the motion is applied as a force at the base: dashpot coefficient x input velocity
         model BasicBuilder -ndm 2 -ndf 3
         timeSeries Path 1 -dt $motionDT -filePath $velocityFile -factor $dashpotC
         pattern Plain 10 1 {
             load 1  1.0 0.0 0.0
         }

         constraints Penalty 1.e16 1.e16
         test        NormDispIncr 1.0e-3 35 1
         algorithm   KrylovNewton
         numberer    RCM
         system      ProfileSPD
         integrator  Newmark $gamma $beta
         rayleigh    $a0 $a1 0.0 0.0
         analysis    Transient

         set ok [analyze $nSteps $dT]

   .. tab:: Python

      .. code-block:: python

         # the motion is applied as a force at the base: dashpot coefficient x input velocity
         ops.model('BasicBuilder', '-ndm', 2, '-ndf', 3)
         ops.timeSeries('Path', 1, '-dt', motionDT, '-filePath', velocityFile, '-factor', dashpotC)
         ops.pattern('Plain', 10, 1)
         ops.load(1, 1.0, 0.0, 0.0)

         ops.constraints('Penalty', 1.e16, 1.e16)
         ops.test('NormDispIncr', 1.0e-3, 35, 1)
         ops.algorithm('KrylovNewton')
         ops.numberer('RCM')
         ops.system('ProfileSPD')
         ops.integrator('Newmark', gamma, beta)
         ops.rayleigh(a0, a1, 0.0, 0.0)
         ops.analysis('Transient')

         ok = ops.analyze(nSteps, dT)

If the analysis fails to converge, the scripts continue to the end of the motion with the time step halved and then quartered.

Results
*******

The recorders write the displacements, accelerations, and pore pressures of the corner nodes, and the stresses and strains at the element centers, every 0.05 s. The figures below were made with ``plotResults.py`` from two runs, one with ``grade`` set to 0.0 (level ground) and one with the default 2% slope, in directories ``flat`` and ``slope``:

.. code-block:: bash

   python plotResults.py flat slope

When residual displacements are plotted, the displacement of the base of the column must be subtracted from the nodal displacements.

.. figure:: figures/effStressDisplacement.png
   :align: center
   :figclass: align-center

   Horizontal displacement relative to the base of the column for level ground and for the 2% slope: residual displacement profile (left) and surface displacement history (right).

The loose sand liquefies in both cases, and nearly all of the displacement occurs in the loose layer. On level ground the residual surface displacement is about 0.03 m. On the 2% slope the static shear stress drives the liquefied soil downslope, and the residual displacement grows to about 0.14 m, more than four times the level ground value.

.. figure:: figures/effStressSummaryFlat.png
   :align: center
   :figclass: align-center

   Stress-strain response, stress path, and excess pore pressure ratio at depths of 3 m, 7 m, and 16 m for level ground.

.. figure:: figures/effStressSummarySlope.png
   :align: center
   :figclass: align-center

   Stress-strain response, stress path, and excess pore pressure ratio at depths of 3 m, 7 m, and 16 m for the 2% slope.

The figures above summarize the response at depths of 3 m and 7 m in the loose sand and 16 m in the dense sand. In the loose sand at 7 m the excess pore pressure ratio approaches 1.0 but does not quite reach it, while the vertical effective stress falls close to zero and large shear strains develop. On the slope these shear strains accumulate in the downslope direction. The excess pore pressures in the dense sand at 16 m are smaller, and the shear strains remain small. After the strong shaking the excess pore pressures dissipate.

References
**********

.. [#Joyner1975] Joyner, W.B. and Chen, A.T.F. (1975). "Calculation of nonlinear ground response in earthquakes." Bulletin of the Seismological Society of America, 65(5), 1315-1336.

.. [#Kramer1996] Kramer, S.L. (1996). Geotechnical Earthquake Engineering. Prentice Hall, Upper Saddle River, NJ.

.. [#Lysmer1969] Lysmer, J. and Kuhlemeyer, A.M. (1969). "Finite dynamic model for infinite media." Journal of the Engineering Mechanics Division, ASCE, 95, 859-877.
