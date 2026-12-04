Three-Dimensional Site Response Analysis of Sloping Ground
----------------------------------------------------------

Example prepared by: |chris| and |pedro|, University of Washington

Introduction
************

This example describes a three-dimensional effective stress site response analysis of a gently sloping site. The layered profile of cohesionless soil over bedrock has a 2% grade perpendicular to the direction of shaking. A single column of 3D brick elements, supported vertically at its base and with periodic boundary conditions in both horizontal directions, represents the infinite slope. A Lysmer-Kuhlemeyer [#Lysmer1969]_ dashpot at the base accounts for the finite rigidity of the underlying elastic medium, and the earthquake is applied at the base following Joyner and Chen [#Joyner1975]_. Background on site response analysis can be found in Kramer [#Kramer1996]_.

The soil profile is the same as in the :doc:`effectiveStressSiteResponse` example, and many details of the two analyses are the same. The difference is that here the slope is perpendicular to the direction of shaking, which needs a 3D model.

.. list-table::
   :header-rows: 1
   :widths: 40 30 30

   * - Purpose
     - Tcl
     - Python
   * - Main input file
     - :download:`freeField3D.tcl <exampleScripts/siteResponse3D/freeField3D.tcl>`
     - :download:`freeField3D.py <exampleScripts/siteResponse3D/freeField3D.py>`
   * - Input velocity time history
     - :download:`yerbaNSvelocity.out <exampleScripts/siteResponse3D/yerbaNSvelocity.out>`
     - :download:`yerbaNSvelocity.out <exampleScripts/siteResponse3D/yerbaNSvelocity.out>`
   * - Plot the results
     -
     - :download:`plotResults.py <exampleScripts/siteResponse3D/plotResults.py>`

To run the example, download the input file and the velocity time history into the same directory and run it, i.e. ``OpenSees freeField3D.tcl`` or ``python freeField3D.py``. The analysis takes about 20 seconds. The plotting script is not needed for the analysis; it shows how plots of the results can be made from the recorded output.

.. note::

   The original script was written for an older version of OpenSees and used Matlab and GiD for post-processing. It no longer runs as written, because current versions of OpenSees do not accept a time series defined inside the ``pattern`` command; here the input motion is defined with a separate ``timeSeries Path`` command. The scripts have also been restructured so that the site is easy to change: the slope, the layer thicknesses, the element size and the input motion are set at the top of the script, and the mesh is generated from them. The model itself is unchanged, and the Tcl script reproduces the results of the original exactly.

Model Description
*****************

.. figure:: figures/siteResponse3DSchematic.png
   :align: center
   :figclass: align-center

   Schematic of the 3D site response model.

The soil profile consists of a 10 m layer of loose sand (relative density of about 40%) over a 20 m layer of denser sand (relative density of about 75%). The site is an infinite slope with a 2% grade and is underlain by an elastic half-space (bedrock). The water table is 2 m below the ground surface, so the loose sand is modeled with two materials: a 2 m moist crust and 8 m of saturated sand.

The vertical direction is the global y direction. The excitation is applied in the x direction, and the slope is in the z direction, perpendicular to the shaking.

Input
=====

Everything needed to model a different site of the same type is set in the first section of the script. The layers are listed from the base of the column up. The top layer is the crust above the water table, so the water table is at the bottom of the top layer.

.. tabs::

   .. tab:: Tcl

      .. code-block:: tcl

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

   .. tab:: Python

      .. code-block:: python

         # grade of slope (%), the slope is in the z direction (shaking is in the x direction)
         grade = 2.0

         # layer thicknesses (m), listed from the base of the column up:
         #   layer 1 = dense sand, layer 2 = saturated loose sand, layer 3 = moist loose sand.
         # The water table is at the bottom of layer 3, i.e. layer 3 is the crust above the water table.
         layerThick = [20.0, 8.0, 2.0]

         # target element height (m); each layer is divided into equal elements close to this size
         eleSize = 0.5

         # plan dimensions of the soil column (m), in x and in z
         colWidth = 2.0

         # input motion: velocity time history file, its time step (s) and number of points
         velocityFile = 'yerbaNSvelocity.out'
         motionDT = 0.005
         motionSteps = 7990

Mesh Geometry
=============

The column is a single stack of 8-node brick elements, one element in each horizontal direction, 2 m by 2 m in plan. Each layer is divided into equal elements close to ``eleSize`` in height: with the default input there are 40 elements in the dense sand, 16 in the saturated loose sand and 4 in the crust, for 60 elements and 244 nodes in total.

The script first steps up through the layers, recording the elevation of every level of nodes in ``levelY`` and the layer of each element in ``eleLayer``.

.. tabs::

   .. tab:: Tcl

      .. code-block:: tcl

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

   .. tab:: Python

      .. code-block:: python

         levelY = [0.0]
         eleLayer = []
         yBase = 0.0
         for layer, thick in enumerate(layerThick, start=1):
             nEle = max(1, int(thick / eleSize + 0.5))
             dy = thick / nEle
             for k in range(1, nEle + 1):
                 levelY.append(yBase + k * dy)
                 eleLayer.append(layer)
             yBase += thick

Each level has four nodes, numbered 4L-3 to 4L for level L, at the corners (0,0), (0,W), (W,W) and (W,0) of the column in the x-z plane. All nodes have four degrees-of-freedom: the three displacements and the pore pressure. The pore pressure is fixed (drained) at the nodes above the water table.

.. tabs::

   .. tab:: Tcl

      .. code-block:: tcl

         model BasicBuilder -ndm 3 -ndf 4

         for {set L 1} {$L <= $nLevels} {incr L} {
             set y [lindex $levelY [expr $L-1]]
             set n [expr 4*$L-3]
             foreach nodeTag [list $n [expr $n+1] [expr $n+2] [expr $n+3]] x [list 0.0 0.0 $colWidth $colWidth] z [list 0.0 $colWidth $colWidth 0.0] {
                 node $nodeTag $x $y $z

                 # pore pressure is zero (drained) above the water table
                 if {$y >= $soilThick - $waterTable - 1.0e-6} {
                     fix $nodeTag 0 0 0 1
                 }
             }
         }

   .. tab:: Python

      .. code-block:: python

         ops.model('BasicBuilder', '-ndm', 3, '-ndf', 4)

         for L in range(1, nLevels + 1):
             y = levelY[L - 1]
             n = 4 * L - 3
             for nodeTag, x, z in ((n, 0.0, 0.0), (n + 1, 0.0, colWidth),
                                   (n + 2, colWidth, colWidth), (n + 3, colWidth, 0.0)):
                 ops.node(nodeTag, x, y, z)

                 # pore pressure is zero (drained) above the water table
                 if y >= soilThick - waterTable - 1.0e-6:
                     ops.fix(nodeTag, 0, 0, 0, 1)

Boundary Conditions
===================

The four base nodes are fixed vertically and in the z (slope) direction, and are tied together in the x direction, which is the direction of the dashpot and the excitation. Above the base, the four nodes of each level are tied together in all three displacement directions with :ref:`equalDOF`. These periodic boundary conditions make the column behave as part of an infinite slope. The pore pressure degrees-of-freedom are **not** tied together.

.. tabs::

   .. tab:: Tcl

      .. code-block:: tcl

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

   .. tab:: Python

      .. code-block:: python

         # base of the column: fixed vertically and in z, free to move in x (the dashpot direction)
         for i in range(1, 5):
             ops.fix(i, 0, 1, 1, 0)
         ops.equalDOF(1, 2, 1)
         ops.equalDOF(1, 3, 1)
         ops.equalDOF(1, 4, 1)

         # periodic boundary: the four nodes of every other level move together
         for L in range(2, nLevels + 1):
             n = 4 * L - 3
             ops.equalDOF(n, n + 1, 1, 2, 3)
             ops.equalDOF(n, n + 2, 1, 2, 3)
             ops.equalDOF(n, n + 3, 1, 2, 3)

Soil Materials
==============

Each layer is modeled with a :ref:`PressureDependentMultiYield02` material whose tag is the layer number. The parameters follow the recommended values for the relative density of each layer. The densities are total densities: moist above the water table and saturated below it.

The slope is modeled through the gravity body forces. On a slope of angle :math:`\theta`, gravity has a component :math:`g\cos\theta` normal to the slope (in y) and a component :math:`g\sin\theta` down the slope (in z), and the second component produces the static shear stress that drives the slope deformation.

.. tabs::

   .. tab:: Tcl

      .. code-block:: tcl

         # body force accelerations: gravity has components in y and, because of the slope, in z
         set g     -9.81
         set slope [expr atan($grade/100.0)]
         set xWgt  0.0
         set yWgt  [expr $g*cos($slope)]
         set zWgt  [expr $g*sin($slope)]

         # layer 2: saturated loose sand
         nDMaterial PressureDependMultiYield02 2 3 2.24 9.0e4 2.2e5 32 0.1 101.0 0.5 26 0.067 0.23 0.06 0.27 20 5.0 3.0 1.0 0.0 0.77 0.9 0.02 0.7 101.0
         ...
         # fluid bulk modulus (kPa), permeability (m/s) and void ratio of each layer
         set uBulk {2.2e6  2.2e6  2.2e6}
         set perm  {1.0e-2 1.0e-5 1.0e-2}
         set eVoid {0.47   0.77   0.77}

   .. tab:: Python

      .. code-block:: python

         # body force accelerations: gravity has components in y and, because of the slope, in z
         g = -9.81
         slope = math.atan(grade / 100.0)
         xWgt = 0.0
         yWgt = g * math.cos(slope)
         zWgt = g * math.sin(slope)

         # layer 2: saturated loose sand
         ops.nDMaterial('PressureDependMultiYield02', 2, 3, 2.24, 9.0e4, 2.2e5, 32, 0.1,
                        101.0, 0.5, 26, 0.067, 0.23, 0.06,
                        0.27, 20, 5.0, 3.0, 1.0,
                        0.0, 0.77, 0.9, 0.02, 0.7, 101.0)
         ...
         # fluid bulk modulus (kPa), permeability (m/s) and void ratio of each layer
         uBulk = [2.2e6, 2.2e6, 2.2e6]
         perm = [1.0e-2, 1.0e-5, 1.0e-2]
         eVoid = [0.47, 0.77, 0.77]

Soil Elements
=============

The soil is modeled with :ref:`SSPbrickUP` elements. These are 8-node bricks with a u-p formulation that use stabilized single-point integration, with an additional stabilization of the fluid phase in the incompressible-impermeable limit. They are a much cheaper alternative to the 20-node 20_8_BrickUP element. The elements are created with the following syntax:

.. code-block:: tcl

   element SSPbrickUP $eleTag $n1 ... $n8 $matTag $fBulk $fDen $k1 $k2 $k3 $void $alpha $b1 $b2 $b3

where ``$fBulk`` is the bulk modulus of the pore fluid (2.2e6 kPa for water), ``$fDen`` is the fluid mass density (1.0 Mg/m\ :sup:`3`), ``$k1``, ``$k2`` and ``$k3`` are the permeabilities in x, y and z, ``$void`` is the void ratio, ``$alpha`` is the stabilization parameter (1.5e-6), and ``$b1``, ``$b2`` and ``$b3`` are the body force accelerations. As in the 2D example, the body forces are the components of gravity, not unit weights, and the permeabilities are set to 1.0 m/s for the gravity analysis so that the hydrostatic pore pressures develop quickly.

Element j connects the four nodes of level j (its bottom face) to the four nodes of level j+1 (its top face), so its nodes are 4j-3 to 4j+4.

.. tabs::

   .. tab:: Tcl

      .. code-block:: tcl

         set alpha 1.5e-6
         for {set j 1} {$j <= $nElemT} {incr j 1} {
             set layer [lindex $eleLayer [expr $j-1]]
             set n1    [expr 4*$j-3]
             set nodes [list $n1 [expr $n1+1] [expr $n1+2] [expr $n1+3] [expr $n1+4] [expr $n1+5] [expr $n1+6] [expr $n1+7]]

             # permeabilities are set to 1.0 m/s for the gravity analysis and updated afterwards
             eval element SSPbrickUP $j $nodes $layer [lindex $uBulk [expr $layer-1]] 1.0 1.0 1.0 1.0 [lindex $eVoid [expr $layer-1]] $alpha $xWgt $yWgt $zWgt
         }

   .. tab:: Python

      .. code-block:: python

         alpha = 1.5e-6
         for j in range(1, nElemT + 1):
             layer = eleLayer[j - 1]
             n1 = 4 * j - 3
             nodes = [n1 + i for i in range(8)]

             # permeabilities are set to 1.0 m/s for the gravity analysis and updated afterwards.
             # The body forces are passed as strings: OpenSeesPy 3.8.0 and earlier read them as
             # zero when they are given as Python floats.
             ops.element('SSPbrickUP', j, *nodes, layer, uBulk[layer - 1], 1.0,
                         1.0, 1.0, 1.0, eVoid[layer - 1], alpha, str(xWgt), str(yWgt), str(zWgt))

After the elements are created, the coordinates of the soil nodes are obtained from OpenSees with ``getNodeTags`` and ``nodeCoord`` and written to ``nodes.out``, so that ``plotResults.py`` can find the depth of each recorded node:

.. tabs::

   .. tab:: Tcl

      .. code-block:: tcl

         # write the coordinates of the soil nodes for plotResults.py
         set f [open nodes.out w]
         foreach n [getNodeTags] { puts $f "$n [nodeCoord $n]" }
         close $f

   .. tab:: Python

      .. code-block:: python

         # write the coordinates of the soil nodes for plotResults.py
         with open('nodes.out', 'w') as f:
             for n in ops.getNodeTags():
                 print(n, *ops.nodeCoord(n), file=f)

.. warning::

   OpenSeesPy 3.8.0 and earlier versions read the optional body forces of the ``SSPbrickUP`` element as zero when they are given as Python numbers, so the model would have no gravity load. The Python script passes them as strings, which works with both old and new versions.

Lysmer Dashpots
===============

Dashpots are placed at the base of the column in the x and z directions using :ref:`zeroLength` elements with a :ref:`Viscous` material. The dashpot coefficient is the product of the bedrock mass density (2.5 Mg/m\ :sup:`3`), the bedrock shear wave velocity (700 m/s), and the plan area of the column. Because the base nodes are fixed in z, only the x dashpot is active in this model; the z dashpot is kept from the original script.

.. tabs::

   .. tab:: Tcl

      .. code-block:: tcl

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

   .. tab:: Python

      .. code-block:: python

         ops.model('BasicBuilder', '-ndm', 3, '-ndf', 3)

         rockVS = 700.0
         rockDen = 2.5
         dashpotC = rockVS * rockDen * colWidth * colWidth

         dashF = nNodeT + 1
         dashX = nNodeT + 2
         dashZ = nNodeT + 3
         ops.node(dashF, 0.0, 0.0, 0.0)
         ops.node(dashX, 0.0, 0.0, 0.0)
         ops.node(dashZ, 0.0, 0.0, 0.0)
         ops.fix(dashF, 1, 1, 1)
         ops.fix(dashX, 0, 1, 1)
         ops.fix(dashZ, 1, 1, 0)
         ops.equalDOF(1, dashX, 1)
         ops.equalDOF(1, dashZ, 3)

         ops.uniaxialMaterial('Viscous', numLayers + 1, dashpotC, 1)
         ops.element('zeroLength', nElemT + 1, dashF, dashX, '-mat', numLayers + 1, '-dir', 1)
         ops.element('zeroLength', nElemT + 2, dashF, dashZ, '-mat', numLayers + 1, '-dir', 3)

Analysis
********

The analysis has two phases, each with its own recorders: a gravity analysis that sets up the initial stresses, including the static shear stress due to the slope, and the dynamic analysis.

Gravity Analysis
================

The materials are first set to behave elastically using :ref:`updateMaterialStage`, and the analysis is run with large time steps to obtain the initial stress state. The materials are then switched to elastoplastic behavior and the analysis continued.

.. tabs::

   .. tab:: Tcl

      .. code-block:: tcl

         model BasicBuilder -ndm 3 -ndf 4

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

         analyze     20 5.0e2

         # plastic gravity analysis
         for {set i 1} {$i <= $numLayers} {incr i} {
             updateMaterialStage -material $i -stage 1
         }
         analyze     40 5.0e-2

   .. tab:: Python

      .. code-block:: python

         ops.model('BasicBuilder', '-ndm', 3, '-ndf', 4)

         # elastic gravity analysis
         for i in range(1, numLayers + 1):
             ops.updateMaterialStage('-material', i, '-stage', 0)

         ops.constraints('Penalty', 1.e14, 1.e14)
         ops.test('NormDispIncr', 1e-5, 30, 1)
         ops.algorithm('Newton')
         ops.numberer('Plain')
         ops.system('SparseGeneral')
         ops.integrator('Newmark', gamma, beta)
         ops.analysis('Transient')

         ops.analyze(20, 5.0e2)

         # plastic gravity analysis
         for i in range(1, numLayers + 1):
             ops.updateMaterialStage('-material', i, '-stage', 1)
         ops.analyze(40, 5.0e-2)

Updating the Permeability
=========================

After gravity, the permeabilities of each element are set to the values for its layer with the ``setParameter`` command. The saturated loose sand (layer 2) has a much lower permeability, 1.0e-5 m/s, than the other layers, 1.0e-2 m/s.

.. tabs::

   .. tab:: Tcl

      .. code-block:: tcl

         for {set j 1} {$j <= $nElemT} {incr j 1} {
             set k [lindex $perm [expr [lindex $eleLayer [expr $j-1]]-1]]
             setParameter -val $k -ele $j xPerm
             setParameter -val $k -ele $j yPerm
             setParameter -val $k -ele $j zPerm
         }

   .. tab:: Python

      .. code-block:: python

         for j in range(1, nElemT + 1):
             k = perm[eleLayer[j - 1] - 1]
             ops.setParameter('-val', k, '-ele', j, 'xPerm')
             ops.setParameter('-val', k, '-ele', j, 'yPerm')
             ops.setParameter('-val', k, '-ele', j, 'zPerm')

Dynamic Analysis
================

The time is reset to zero and new recorders are created before the dynamic analysis. The earthquake is applied as a horizontal force in the x direction at the base of the column, equal to the dashpot coefficient times the input velocity time history [#Joyner1975]_. The velocity time history, ``yerbaNSvelocity.out``, is the one provided with the original example; it has 7990 values at a time step of 0.005 s. As in the original script, no Rayleigh damping is used: the energy dissipation comes from the hysteretic behavior of the soil and the dashpot.

.. tabs::

   .. tab:: Tcl

      .. code-block:: tcl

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

         set ok [analyze $nSteps $dT]

   .. tab:: Python

      .. code-block:: python

         # the motion is applied as a force in x at the base: dashpot coefficient x input velocity
         ops.timeSeries('Path', 1, '-dt', motionDT, '-filePath', velocityFile, '-factor', dashpotC)
         ops.pattern('Plain', 10, 1)
         ops.load(1, 1.0, 0.0, 0.0, 0.0)

         ops.constraints('Penalty', 1.e14, 1.e14)
         ops.test('NormDispIncr', 1.0e-3, 55, 1)
         ops.algorithm('KrylovNewton')
         ops.numberer('Plain')
         ops.system('SparseGeneral')
         ops.integrator('Newmark', gamma, beta)
         ops.analysis('Transient')

         ok = ops.analyze(nSteps, dT)

If the analysis fails to converge, the scripts continue to the end of the motion with the time step halved and then quartered. With the default input this happens once, late in the motion (at about 34 s).

Results
*******

The recorders write the displacements, accelerations and pore pressures of all the soil nodes, and the stresses and strains in the elements, every 0.05 s. The figures below were made with ``plotResults.py``.

.. figure:: figures/siteResponse3Dsurface.png
   :align: center
   :figclass: align-center

   Surface displacement relative to the base in the direction of shaking (u) and down the slope (w), and the excess pore pressure ratio in the middle of the liquefiable layer (6 m depth).

The slope is initially stable, but once the excess pore pressure ratio in the saturated loose sand approaches 1.0, at about 10 s, the slope starts to move down the slope. The down-slope displacement continues to grow for as long as the shaking keeps the loose sand liquefied, reaching about 0.7 m at the end of the motion, while the displacement in the direction of shaking remains small. If the analysis were continued after the end of the motion, the excess pore pressures would dissipate and the slope would stabilize again.

.. figure:: figures/siteResponse3Dprofiles.png
   :align: center
   :figclass: align-center

   Profiles of down-slope displacement (left) and excess pore pressure ratio (right) at several times during the shaking.

The profiles show that the down-slope displacement is concentrated in the saturated loose sand, between about 5 m and 9 m depth, where the excess pore pressure ratio is close to 1.0. In the dense sand below, the excess pore pressure ratio decreases with depth and the soil moves very little.

.. note::

   The Tcl and Python scripts give the same results until the loose sand liquefies. After that, small numerical differences between the OpenSees and OpenSeesPy builds used to test the scripts grow, because the slope is close to unstable, and the final down-slope displacements differ by about 3% (0.68 m with Tcl, 0.70 m with Python).

References
**********

.. [#Joyner1975] Joyner, W.B. and Chen, A.T.F. (1975). "Calculation of nonlinear ground response in earthquakes." Bulletin of the Seismological Society of America, 65(5), 1315-1336.

.. [#Kramer1996] Kramer, S.L. (1996). Geotechnical Earthquake Engineering. Prentice Hall, Upper Saddle River, NJ.

.. [#Lysmer1969] Lysmer, J. and Kuhlemeyer, A.M. (1969). "Finite dynamic model for infinite media." Journal of the Engineering Mechanics Division, ASCE, 95, 859-877.
