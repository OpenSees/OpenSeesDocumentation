Laterally Loaded Pile
---------------------

Example prepared by: |chris| and |pedro|, University of Washington

Introduction
************

This example describes the OpenSees implementation of a simple laterally loaded pile. The problem is modeled as a beam on a nonlinear Winkler foundation (BNWF), using displacement-based beam elements for the pile and nonlinear spring elements to represent the vertical and lateral response of the surrounding soil. Only a static analysis is considered.

.. figure:: figures/BnwfSchematic.png
   :align: center
   :width: 400px
   :figclass: align-center

   Schematic representation of the BNWF model.

The analysis is made up of a main input file, three procedures defining the soil constitutive behavior, and a file defining the pile section:

.. list-table::
   :header-rows: 1
   :widths: 40 30 30

   * - Purpose
     - Tcl
     - Python
   * - Main input file
     - :download:`staticBNWFpile.tcl <exampleScripts/laterallyLoadedPile/staticBNWFpile.tcl>`
     - :download:`staticBNWFpile.py <exampleScripts/laterallyLoadedPile/staticBNWFpile.py>`
   * - p-y spring parameters
     - :download:`get_pyParam.tcl <exampleScripts/laterallyLoadedPile/get_pyParam.tcl>`
     - :download:`get_pyParam.py <exampleScripts/laterallyLoadedPile/get_pyParam.py>`
   * - t-z spring parameters
     - :download:`get_tzParam.tcl <exampleScripts/laterallyLoadedPile/get_tzParam.tcl>`
     - :download:`get_tzParam.py <exampleScripts/laterallyLoadedPile/get_tzParam.py>`
   * - Q-z spring parameters
     - :download:`get_qzParam.tcl <exampleScripts/laterallyLoadedPile/get_qzParam.tcl>`
     - :download:`get_qzParam.py <exampleScripts/laterallyLoadedPile/get_qzParam.py>`
   * - Pile section
     - :download:`elasticPileSection.tcl <exampleScripts/laterallyLoadedPile/elasticPileSection.tcl>`
     - :download:`elasticPileSection.py <exampleScripts/laterallyLoadedPile/elasticPileSection.py>`
   * - Plot the results
     -
     - :download:`plotResults.py <exampleScripts/laterallyLoadedPile/plotResults.py>`

To run the example, download the files for your chosen language into a single directory and run the main input file from that directory, i.e. ``OpenSees staticBNWFpile.tcl`` or ``python staticBNWFpile.py``.

Model Description
*****************

The geometry is simple. There is a single layer of cohesionless soil, and the groundwater table is assumed to be well below the tip of the pile. The pile geometry controls the meshing of the problem: the user specifies the length of the pile head above the ground surface, **L1 = 1 m**, the embedded pile length, **L2 = 20 m**, and the number of elements to be used to model the pile, **nElePile = 84**. The pile diameter of **1 m** is also used in the soil constitutive modeling.

.. tabs::

   .. tab:: Tcl

      .. code-block:: tcl

         # Basic units are kN and meters

         wipe

         # length of pile head (above ground surface) (m)
         set L1 1.0
         # length of embedded pile (below ground surface) (m)
         set L2 20.0
         # pile diameter
         set diameter 1.0

         # number of pile elements
         set nElePile 84
         # pile element length
         set eleSize [expr ($L1+$L2)/$nElePile]

         # number of total pile nodes
         set nNodePile [expr 1 + $nElePile]

   .. tab:: Python

      .. code-block:: python

         import time
         import openseespy.opensees as ops

         from get_pyParam import get_pyParam
         from get_tzParam import get_tzParam
         from get_qzParam import get_qzParam
         from elasticPileSection import elasticPileSection

         # Basic units are kN and meters

         ops.wipe()

         # length of pile head (above ground surface) (m)
         L1 = 1.0
         # length of embedded pile (below ground surface) (m)
         L2 = 20.0
         # pile diameter
         diameter = 1.0

         # number of pile elements
         nElePile = 84
         # pile element length
         eleSize = (L1 + L2) / nElePile

         # number of total pile nodes
         nNodePile = 1 + nElePile

The pile axis is oriented in the z-coordinate direction, and all of the nodes are initially located on the z-axis (x- and y-coordinates are zero). Node numbering for each set of nodes begins at the bottom of the pile. The model is created with three separate sets of nodes, the number of nodes depending on the number of elements used and the embedded length of the pile:

* fixed spring nodes 
* slave spring nodes 
* pile nodes 

Spring Nodes
============

The spring nodes are created with three dimensions and three translational degrees-of-freedom. They are generated automatically from the input geometry, and only over the embedded length of the pile.

Since zero-length elements are used for the springs, the two sets of spring nodes share the same locations. The fixed nodes are fixed in all three degrees-of-freedom. The slave nodes are fixed in only two degrees-of-freedom, and are later given equal degrees-of-freedom with the pile nodes.

.. tabs::

   .. tab:: Tcl

      .. code-block:: tcl

         # spring nodes created with 3 dim, 3 dof
         model BasicBuilder -ndm 3 -ndf 3

         # counter to determine number of embedded nodes
         set count 0

         # create spring nodes
         for {set i 1} {$i <= $nNodePile} {incr i} {
           # z-coordinates of nodes depend on element length
             set zCoord [expr $eleSize*($i - 1)]
           # only create spring nodes over embedded length of pile
             if {$zCoord <= $L2} {
                 node $i             0.00   0.00   $zCoord
                 node [expr $i+100]  0.00   0.00   $zCoord
                 set count [expr $count+1]
             }
         }

         # number of embedded nodes
         set nNodeEmbed $count

         # spring node fixities
         for {set i 1} {$i <= $nNodeEmbed} {incr i} {
             fix $i             1   1   1
             fix [expr $i+100]  0   1   1
         }

   .. tab:: Python

      .. code-block:: python

         # spring nodes created with 3 dim, 3 dof
         ops.model('BasicBuilder', '-ndm', 3, '-ndf', 3)

         # counter to determine number of embedded nodes
         count = 0

         # create spring nodes
         for i in range(1, nNodePile + 1):
             # z-coordinates of nodes depend on element length
             zCoord = eleSize * (i - 1)
             # only create spring nodes over embedded length of pile
             if zCoord <= L2:
                 ops.node(i, 0.00, 0.00, zCoord)
                 ops.node(i + 100, 0.00, 0.00, zCoord)
                 count += 1

         # number of embedded nodes
         nNodeEmbed = count

         # spring node fixities
         for i in range(1, nNodeEmbed + 1):
             ops.fix(i, 1, 1, 1)
             ops.fix(i + 100, 0, 1, 1)


.. note::

   The node numbering scheme only handles up to 100 nodes per set. Modifications would be needed to accommodate a larger number of nodes. Can you spot it in the script??

	     
Spring Constitutive Behavior
============================

The springs oriented in the lateral direction represent p-y springs, and the vertically oriented springs represent t-z and Q-z springs for the pile shaft and tip, respectively. Three procedures (``get_pyParam``, ``get_tzParam`` and ``get_qzParam``) define the p-y, t-z and Q-z behavior with depth from the following soil properties:

* soil unit weight, **gamma = 17 kN/m³**
* soil internal friction angle, **phi = 36 degrees**
* soil shear modulus, **Gsoil = 150000 kPa**

The p-y procedure has three options:

* ``puSwitch`` specifies the variation in ultimate lateral resistance with depth. The default, ``puSwitch = 1``, uses the recommendations of the American Petroleum Institute (API) [#API1987]_. The alternative, ``puSwitch = 2``, is the method of Brinch Hansen [#BrinchHansen1961]_.
* ``kSwitch`` specifies the variation in initial stiffness with depth. The default, ``kSwitch = 1``, gives a linear variation of initial stiffness with depth [#API1987]_. The alternative uses a modified version of the API stiffness which varies parabolically with depth after Boulanger et al. [#Boulanger2003]_.
* ``gwtSwitch`` accounts for groundwater in the initial stiffness. The default, ``gwtSwitch = 1``, is for no groundwater.

The t-z and Q-z procedures have no options. The t-z behavior follows Mosher [#Mosher1984]_ and Kulhawy [#Kulhawy1991]_, and the Q-z behavior follows Meyerhof [#Meyerhof1976]_, Vijayvergiya [#Vijayvergiya1977]_, and Kulhawy and Mayne [#KulhawyMayne1990]_.

The p-y springs use the :ref:`PySimple1` uniaxial material, and the t-z and Q-z springs the :ref:`TzSimple1` and :ref:`QzSimple1` materials. The material objects are generated automatically from the geometry and soil properties.

.. tabs::

   .. tab:: Tcl

      .. code-block:: tcl

         # soil unit weight (kN/m^3)
         set gamma  17.0
         # soil internal friction angle (degrees)
         set phi    36.0
         # soil shear modulus at pile tip (kPa)
         set Gsoil  150000

         # select pult definition method for p-y curves
         # API (default) --> 1
         # Brinch Hansen --> 2
         set puSwitch 1

         # variation in coefficent of subgrade reaction with depth for p-y curves
         # API linear variation (default)   --> 1
         # modified API parabolic variation --> 2
         set kSwitch 1

         # effect of ground water on subgrade reaction modulus for p-y curves
         # above gwt --> 1
         # below gwt --> 2
         set gwtSwitch 1

         # specify necessary procedures
         source get_pyParam.tcl
         source get_tzParam.tcl
         source get_qzParam.tcl

         # p-y spring material
         for {set i 1} {$i <= $nNodeEmbed} {incr i} {
           # depth of current py node
             set pyDepth [expr $L2 - $eleSize*($i - 1)]
           # procedure to define pult and y50
             set pyParam [get_pyParam $pyDepth $gamma $phi $diameter $eleSize $puSwitch $kSwitch $gwtSwitch]
             set pult [lindex $pyParam 0]
             set y50  [lindex $pyParam 1]
             uniaxialMaterial PySimple1 $i  2  $pult  $y50  0.0
         }

         # t-z spring material
         for {set i 2} {$i <= $nNodeEmbed} {incr i} {
           # depth of current tz node
             set pyDepth [expr $eleSize*($i - 1)]
           # vertical effective stress at current depth
             set sigV    [expr $gamma*$pyDepth]
           # procedure to define tult and z50
             set tzParam  [get_tzParam $phi $diameter $sigV $eleSize]
             set tult [lindex $tzParam 0]
             set z50  [lindex $tzParam 1]
             uniaxialMaterial TzSimple1 [expr $i+100]  2  $tult  $z50  0.0
         }

         # q-z spring material
           # vertical effective stress at pile tip, no water table (depth is embedded pile length)
             set sigVq   [expr $gamma*$L2]
           # procedure to define qult and z50
             set qzParam [get_qzParam $phi $diameter $sigVq $Gsoil]
             set qult [lindex $qzParam 0]
             set z50q [lindex $qzParam 1]

             uniaxialMaterial QzSimple1 101  2  $qult  $z50q  0.0  0.0

   .. tab:: Python

      .. code-block:: python

         # soil unit weight (kN/m^3)
         gamma = 17.0
         # soil internal friction angle (degrees)
         phi = 36.0
         # soil shear modulus at pile tip (kPa)
         Gsoil = 150000

         # select pult definition method for p-y curves
         # API (default) --> 1
         # Brinch Hansen --> 2
         puSwitch = 1

         # variation in coefficent of subgrade reaction with depth for p-y curves
         # API linear variation (default)   --> 1
         # modified API parabolic variation --> 2
         kSwitch = 1

         # effect of ground water on subgrade reaction modulus for p-y curves
         # above gwt --> 1
         # below gwt --> 2
         gwtSwitch = 1

         # p-y spring material
         for i in range(1, nNodeEmbed + 1):
             # depth of current py node
             pyDepth = L2 - eleSize * (i - 1)
             # procedure to define pult and y50
             pult, y50 = get_pyParam(pyDepth, gamma, phi, diameter, eleSize, puSwitch, kSwitch, gwtSwitch)
             ops.uniaxialMaterial('PySimple1', i, 2, pult, y50, 0.0)

         # t-z spring material
         for i in range(2, nNodeEmbed + 1):
             # depth of current tz node
             pyDepth = eleSize * (i - 1)
             # vertical effective stress at current depth
             sigV = gamma * pyDepth
             # procedure to define tult and z50
             tult, z50 = get_tzParam(phi, diameter, sigV, eleSize)
             ops.uniaxialMaterial('TzSimple1', i + 100, 2, tult, z50, 0.0)

         # q-z spring material
         # vertical effective stress at pile tip, no water table (depth is embedded pile length)
         sigVq = gamma * L2
         # procedure to define qult and z50
         qult, z50q = get_qzParam(phi, diameter, sigVq, Gsoil)
         ops.uniaxialMaterial('QzSimple1', 101, 2, qult, z50q, 0.0, 0.0)

Spring Elements
===============

The soil springs are :ref:`zeroLength` elements connecting the fixed and slave spring nodes. The PySimple1 materials act in the x-direction (the direction of loading), while the TzSimple1 materials, and at the pile tip the QzSimple1 material, act in the z-direction (vertical).

.. tabs::

   .. tab:: Tcl

      .. code-block:: tcl

         # element at the pile tip (has q-z spring)
         element zeroLength 1001  1  101  -mat 1  101  -dir 1  3

         # remaining elements
         for {set i 2} {$i <= $nNodeEmbed} {incr i} {
             element zeroLength [expr $i+1000]  $i  [expr $i+100]  -mat $i [expr $i+100]  -dir 1  3
         }

   .. tab:: Python

      .. code-block:: python

         # element at the pile tip (has q-z spring)
         ops.element('zeroLength', 1001, 1, 101, '-mat', 1, 101, '-dir', 1, 3)

         # remaining elements
         for i in range(2, nNodeEmbed + 1):
             ops.element('zeroLength', i + 1000, i, i + 100, '-mat', i, i + 100, '-dir', 1, 3)

Pile Nodes
==========

The pile nodes are created with three dimensions and six degrees-of-freedom (3 translational, 3 rotational). A :ref:`linearTR` coordinate transformation is used for the pile. The pile nodes are fixed against translation in the y-direction and against rotation about the x- and z-axes. The pile head node, where the load is applied, is fixed separately so that the user can specify a free-head (no rotational fixity) or fixed-head (full rotational fixity) condition at the loading point.

Over the embedded length, the pile nodes are linked to the slave spring nodes using the :ref:`equalDOF` command, with the pile nodes as the master nodes. The two sets of nodes share equal degrees-of-freedom in the x- and z-translational directions only.

.. tabs::

   .. tab:: Tcl

      .. code-block:: tcl

         # pile nodes created with 3 dimensions, 6 degrees of freedom
         model BasicBuilder -ndm 3 -ndf 6

         # create pile nodes
         for {set i 1} {$i <= $nNodePile} {incr i} {
            # z-coordinates of nodes depend on element length
             set zCoord [expr $eleSize*($i - 1)]
             node [expr $i+200] 0.00   0.00   $zCoord
         }

         # create coordinate-transformation object
         geomTransf Linear     1         0.0   -1.0  0.0

         # create fixity at pile head (location of loading)
         fix [expr 200+$nNodePile]     0    1    0    1    0    1

         # create fixities for remaining pile nodes
         for {set i 202} {$i < [expr 200+$nNodePile]} {incr i} {
             fix $i     0    1    0    1    0    1
         }

         # define equal dof between pile and spring nodes
         for {set i 1} {$i <= $nNodeEmbed} {incr i} {
             equalDOF [expr $i+200] [expr $i+100]  1  3
         }

   .. tab:: Python

      .. code-block:: python

         # pile nodes created with 3 dimensions, 6 degrees of freedom
         ops.model('BasicBuilder', '-ndm', 3, '-ndf', 6)

         # create pile nodes
         for i in range(1, nNodePile + 1):
             # z-coordinates of nodes depend on element length
             zCoord = eleSize * (i - 1)
             ops.node(i + 200, 0.00, 0.00, zCoord)

         # create coordinate-transformation object
         ops.geomTransf('Linear', 1, 0.0, -1.0, 0.0)

         # create fixity at pile head (location of loading)
         ops.fix(200 + nNodePile, 0, 1, 0, 1, 0, 1)

         # create fixities for remaining pile nodes
         for i in range(202, 200 + nNodePile):
             ops.fix(i, 0, 1, 0, 1, 0, 1)

         # define equal dof between pile and spring nodes
         for i in range(1, nNodeEmbed + 1):
             ops.equalDOF(i + 200, i + 100, 1, 3)

Pile Section and Elements
=========================

For simplicity the pile is elastic. Instead of using the :ref:`elasticBeamColumn` element, this is done using an elastic section with the :ref:`dispBeamColumn` element, which makes it easy for the user to substitute an elastoplastic fiber section later. The elastic section, defined in ``elasticPileSection``, has the cross-sectional area and moments of inertia of the 1 m diameter pile, a modulus of elasticity E = 25000000 kPa and a shear modulus G = 9615385 kPa. It is combined with an elastic torsional response using a section Aggregator.

.. tabs::

   .. tab:: Tcl

      .. code-block:: tcl

         # elastic pile section (file elasticPileSection.tcl)
         section Elastic 1  25000000 0.785 0.049 0.049 9615385 0.098

         # elastic torsional material for combined 3D section
         uniaxialMaterial Elastic 3000   1.e10

         # create combined 3D section
         set secTag3D 3
         section Aggregator $secTag3D  3000   T   -section 1

         # Gauss-Legendre integration with 3 integration points along each element
         beamIntegration Legendre 1 $secTag3D 3

         for {set i 201} {$i <= [expr 200+$nElePile]} {incr i} {
             element dispBeamColumn  $i  $i  [expr $i+1]  1  1
         }

   .. tab:: Python

      .. code-block:: python

         # elastic pile section (file elasticPileSection.py)
         def elasticPileSection():
             ops.section('Elastic', 1, 25000000, 0.785, 0.049, 0.049, 9615385, 0.098)

             # elastic torsional material for combined 3D section
             ops.uniaxialMaterial('Elastic', 3000, 1.e10)

             # create combined 3D section
             secTag3D = 3
             ops.section('Aggregator', secTag3D, 3000, 'T', '-section', 1)
             return secTag3D

         secTag3D = elasticPileSection()

         # Gauss-Legendre integration with 3 integration points along each element
         ops.beamIntegration('Legendre', 1, secTag3D, 3)

         for i in range(201, 200 + nElePile + 1):
             ops.element('dispBeamColumn', i, i, i + 1, 1, 1)

Recorders
=========

Three recorders are defined:

* the displacements at the pile nodes in all three translational degrees-of-freedom, to obtain the displaced shape of the pile,
* the reaction forces in the p-y springs, to show the lateral soil response,
* the forces in the pile elements, to obtain shear and moment diagrams for the pile.

The recorders only record values every 0.5 seconds of pseudo-time (the variable ``timeStep``), which allows smaller load steps to be used in the analysis.

.. tabs::

   .. tab:: Tcl

      .. code-block:: tcl

         # record information at specified increments
         set timeStep 0.5

         # record displacements at pile nodes
         recorder Node -file pileDisp.out  -time  -nodeRange 201 [expr 200+$nNodePile]  -dof 1 2 3  -dT $timeStep  disp
         # record reaction force in the p-y springs
         recorder Node -file reaction.out  -time  -nodeRange 1 $nNodePile  -dof 1  -dT $timeStep  reaction
         # record element forces in pile elements
         recorder Element -file pileForce.out  -time  -eleRange 201 [expr 200+$nElePile]  -dT $timeStep  globalForce

   .. tab:: Python

      .. code-block:: python

         # record information at specified increments
         timeStep = 0.5

         # record displacements at pile nodes
         ops.recorder('Node', '-file', 'pileDisp.out', '-time', '-nodeRange', 201, 200 + nNodePile,
                      '-dof', 1, 2, 3, '-dT', timeStep, 'disp')
         # record reaction force in the p-y springs
         ops.recorder('Node', '-file', 'reaction.out', '-time', '-nodeRange', 1, nNodePile,
                      '-dof', 1, '-dT', timeStep, 'reaction')
         # record element forces in pile elements
         ops.recorder('Element', '-file', 'pileForce.out', '-time', '-eleRange', 201, 200 + nElePile,
                      '-dT', timeStep, 'globalForce')

Loading
=======

A **3500 kN** load is applied in the positive x-direction at the head of the pile (the uppermost pile node). The domain time is first set to 10 seconds, and a :ref:`pathTimeSeries` time series increases the load linearly from 0 to 3500 kN between 10 and 20 seconds of pseudo-time, after which it is held constant. Setting up the loading in this way allows more control over the analysis.

.. tabs::

   .. tab:: Tcl

      .. code-block:: tcl

         setTime 10.0

         # path time series: load factor 0 until t=10, ramps to 1 at t=20, then held constant
         timeSeries Path 1 -time {0 10 20 10000} -values {0 0 1 1} -factor 1

         # apply point load at the uppermost pile node in the x-direction
         pattern Plain 10 1 {
             load [expr 200+$nNodePile]  3500  0.0  0.0  0.0  0.0  0.0
         }

   .. tab:: Python

      .. code-block:: python

         ops.setTime(10.0)

         # path time series: load factor 0 until t=10, ramps to 1 at t=20, then held constant
         ops.timeSeries('Path', 1, '-time', 0, 10, 20, 10000, '-values', 0, 0, 1, 1, '-factor', 1)

         # apply point load at the uppermost pile node in the x-direction
         ops.pattern('Plain', 10, 1)
         ops.load(200 + nNodePile, 3500, 0.0, 0.0, 0.0, 0.0, 0.0)

Analysis
========

The analysis uses a :ref:`loadControl` integrator with a load step of 0.05. As the load is applied over a 10 second interval, 200 steps would put the last step exactly at the end of loading; 201 steps are used to make sure the last recorded step is at the full load. A Newton algorithm with a NormDispIncr convergence test is used, and the ``Transformation`` constraint handler enforces the equalDOF constraints. The elapsed time of the analysis is printed when it finishes.

.. tabs::

   .. tab:: Tcl

      .. code-block:: tcl

         integrator LoadControl  0.05
         numberer RCM
         system SparseGeneral
         constraints Transformation
         test NormDispIncr 1e-5      20      1
         algorithm Newton
         analysis Static

         set startT [clock seconds]
         puts "Starting Load Application..."
         analyze          201

         set endT [clock seconds]
         puts "Load Application finished..."
         puts "Loading Analysis execution time: [expr $endT-$startT] seconds."

         wipe

   .. tab:: Python

      .. code-block:: python

         ops.integrator('LoadControl', 0.05)
         ops.numberer('RCM')
         ops.system('SparseGeneral')
         ops.constraints('Transformation')
         ops.test('NormDispIncr', 1e-5, 20, 1)
         ops.algorithm('Newton')
         ops.analysis('Static')

         startT = time.time()
         print('Starting Load Application...')
         ops.analyze(201)

         endT = time.time()
         print('Load Application finished...')
         print(f'Loading Analysis execution time: {endT - startT:.0f} seconds.')

         ops.wipe()

Results
*******

The convergence test is created with a print flag of 1, so the norms are printed to the screen at each iteration. The results of interest are in the three recorder files. The script :download:`plotResults.py <exampleScripts/laterallyLoadedPile/plotResults.py>`, run in the same directory as the analysis, plots the displaced shape, the shear and moment diagrams, and the soil reaction (the p-y spring reactions divided by the 0.25 m tributary length) at the final recorded step (pseudo-time 20.05), when the full load is applied. The Tcl and Python versions of the analysis give the same results.

.. figure:: figures/pileResults.png
   :align: center
   :figclass: align-center

   Pile response at the end of loading (OpenSees 3.8).

The pile head displaces 0.47 m and the maximum moment is about 16,000 kN-m, at a depth of about 5.5 m. The soil reactions sum to the applied 3500 kN. The soil reaction is negative from the ground surface to about 8 m deep, then positive until about 13 m deep, has a second smaller negative section, and is nearly zero near the tip of the pile.

Comparison with LPile
*********************

The commercial pile analysis program LPile was used to verify the OpenSees laterally loaded pile model. The LPile analysis used the same geometric and constitutive parameters as the OpenSees analysis, and two cases were considered:

* a free-head case, with no rotational fixity about the y-axis at the pile head,
* a fixed-head case, with full rotational fixity at the pile head.

The comparisons below show the shear and moment diagrams, displaced pile shapes, and lateral soil response from each analysis. The LPile and OpenSees results are fairly similar, especially for the free-head case.

.. figure:: figures/freeComp.png
   :align: center
   :figclass: align-center

   Comparison of OpenSees and LPile analyses for the free-head case.

.. figure:: figures/fixComp.png
   :align: center
   :figclass: align-center

   Comparison of OpenSees and LPile analyses for the fixed-head case.

The main reason for the differences is that the p-y curves used in LPile are not the same as those used in OpenSees. The LPile curves are defined using the method of Reese et al. [#ReeseVanImpe2001]_, while the backbone of the PySimple1 material approximates the API [#API1987]_ recommendations. The two sets of curves have identical initial and ultimate responses, but they differ in form at intermediate displacements.

This is shown in the figure below, which plots the p-y response obtained in the OpenSees simulation alongside the p-y curves used by LPile at several depths. The hyperbolic tangent curves recommended by the API do not match those used by LPile, especially for displacements between about 0.001 and 0.037 m, where PySimple1 returns greater forces than LPile. Where the pile displacements are large, the LPile and OpenSees soil reactions are nearly identical, but as the displacements become smaller with depth the soil reactions begin to differ. This difference in lateral soil response is the main reason for the small differences in the shear and moment diagrams and displaced shapes.

.. figure:: figures/pyComp.png
   :align: center
   :figclass: align-center

   Comparison of p-y curves for the LPile and OpenSees analyses.

Overall, the agreement between the OpenSees and LPile analyses shows that the BNWF model in OpenSees gives sensible results for laterally loaded piles. The OpenSees simulation predicts maximum pile shear, moment, and deflection demands similar to those from LPile, and the discrepancies are attributable to known differences between the two analysis methods.

References
**********

.. [#API1987] American Petroleum Institute (API) (1987). Recommended Practice for Planning, Designing and Constructing Fixed Offshore Platforms. API Recommended Practice 2A(RP-2A), Washington D.C, 17th edition.

.. [#BrinchHansen1961] Brinch Hansen, J. (1961). "The ultimate resistance of rigid piles against transversal forces." Bulletin No. 12, Geoteknisk Institute, Copenhagen, 59.

.. [#Boulanger2003] Boulanger, R. W., Kutter, B. L., Brandenberg, S. J., Singh, P., and Chang, D. (2003). Pile Foundations in liquefied and laterally spreading ground during earthquakes: Centrifuge experiments and analyses. Center for Geotechnical Modeling, University of California at Davis, Davis, CA. Rep. UCD/CGM-03/01.

.. [#Kulhawy1991] Kulhawy, F.H. (1991). "Drilled shaft foundations." Foundation engineering handbook, 2nd Ed., Chap 14, H.-Y. Fang ed., Van Nostrand Reinhold, New York.

.. [#KulhawyMayne1990] Kulhawy, F.H. and Mayne, P.W. (1990). Manual on Estimating Soil Properties for Foundation Design. Electrical Power Research Institute. EPRI EL-6800, Project 1493-6 Final Report.

.. [#Meyerhof1976] Meyerhof G.G. (1976). "Bearing capacity and settlement of pile foundations." J. Geotech. Eng. Div., ASCE, 102(3), 195-228.

.. [#Mosher1984] Mosher, R.L. (1984). "Load transfer criteria for numerical analysis of axial loaded piles in sand." U.S. Army Engineering and Waterways Experimental Station, Automatic Data Processing Center, Vicksburg, Miss.

.. [#ReeseVanImpe2001] Reese, L.C. and Van Impe, W.F. (2001), Single Piles and Pile Groups Under Lateral Loading. A.A. Balkema, Rotterdam, Netherlands.

.. [#Vijayvergiya1977] Vijayvergiya, V.N. (1977). "Load-movement characteristics of piles." Proc., Ports 77 Conf., ASCE, New York.
