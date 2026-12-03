.. _elasticFramePushoverExample:

Elastic Frame Pushover Example
------------------------------

Introduction
*************

.. figure:: figures/ElasticFramePushover.png
  :align: center
  :figclass: align-center

This example is of a three story, three bay elastic frame structure, as shown in the figure, subject to static gravity loads followed by a displacement controlled pushover analysis to a roof drift of 2%. The frame is one of the two perimeter moment frames, in the direction of loading, of a 90 ft by 90 ft building. The model consists of twenty nodes, twenty one force-based beam-column elements with elastic sections for the frame, a gravity (leaning) column made of three elastic beam-column elements, two load patterns (one with distributed gravity loads on the beams and one with lateral nodal loads), and constraints that totally fix the nodes at the base of the building.

The complete scripts are available here: :download:`ElasticFramePushover.tcl <exampleScripts/ElasticFramePushover.tcl>` **(Tcl)** and :download:`ElasticFramePushover.py <exampleScripts/ElasticFramePushover.py>` **(Python)**.

.. note::
   #. All lines that begin with **#** are comments. They are ignored by the interpreter but are useful for documenting the code. When creating your own input scripts you are **highly encouraged** to use comments.
   #. For brevity it is possible to put a comment after a command by using the **;** to signify the end of the command.
   #. The printing of information to the screen makes this example more complicated than it needs to be. If you don't understand it, you can ignore it for now.

Parameters
**********

Before we build the model we set some parameters using variables and expression evaluation. We set variables for the floor loads (the total weight of each floor of the building), and the number of bays in the orthogonal direction, **numOrthogBays**. From these we compute the distributed loads on the frame beams, and the loads on the gravity column. As the frame is on the perimeter of the building, its beams carry the floor load from half an orthogonal bay, i.e. a fraction 1/(2 numOrthogBays) = 1/8 of the floor load. As the frame is one of two frames resisting the lateral load, it is also responsible for the PDelta effects from half the floor load; the remaining 1/2 - 1/8 = 3/8 of the floor load is applied to the gravity column. In Tcl we use the **set** and **expr** commands; in Python these are ordinary variable assignments.

.. tabs::

   .. tab:: Tcl

      .. code-block:: tcl

         # Units: kips, in, sec

         set ft  12.0
         set Load1 1185.0
         set Load2 1185.0
         set Load3  970.0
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

   .. tab:: Python

      .. code-block:: python

         import openseespy.opensees as ops

         # Units: kips, in, sec

         ft = 12.0
         Load1 = 1185.0
         Load2 = 1185.0
         Load3 = 970.0
         numOrthogBays = 4  # bays in orthogonal direction, the frame is on the building perimeter

         # set distributed loads on frame beams: perimeter frame carries half an orthogonal bay
         frameFrac = 1.0 / (2 * numOrthogBays)
         w1 = frameFrac * Load1 / (90 * ft)  # frame 90 ft long
         w2 = frameFrac * Load2 / (90 * ft)
         w3 = frameFrac * Load3 / (90 * ft)

         # set gravity column loads: frame is 1 of 2 lateral frames so is responsible for half the
         # floor load for PDelta, the part not on the frame beams goes on the gravity column (3/8 for 4 bays)
         gravFrac = 0.5 - frameFrac
         P1 = gravFrac * Load1
         P2 = gravFrac * Load2
         P3 = gravFrac * Load3

Model Definition
*****************

The members are modeled with :ref:`forceBeamColumn` elements. Each element requires a geometric transformation and a :ref:`beamIntegration` rule, which in turn identifies the section placed at each integration point. For this example all the columns have a PDelta transformation, and all the beams a Linear transformation.

An :ref:`ElasticSection` is defined for each of the five member sizes, using the area and moment of inertia of the steel shape, and a Lobatto integration rule with five integration points is defined for each section. Because the sections are elastic, the force-based element gives the same results as the ``elasticBeamColumn`` element; replacing the elastic sections with nonlinear sections (for example fiber sections) is all that is required to turn this into a nonlinear pushover model.

The gravity column, to the right of the frame, accounts for the PDelta effects of the gravity loads carried by the rest of the building. It is modeled with :ref:`elasticBeamColumn` elements, using the same PDelta transformation as the frame columns, with moments released at both ends (``-release 3``) so that the column carries only axial load and contributes no lateral stiffness. Its axial stiffness is set to 3 times that of a W14X311 column. Because the moments are released, there is no rotational stiffness at the gravity column nodes, and so their rotations are fixed. At each floor the horizontal displacement of the gravity column node is tied to that of the adjacent frame node using the :ref:`equalDOF` command.

.. note::
    Because the model is planar and is comprised of beam-column elements, the spatial dimension of the mesh (``ndm``) is specified as **2** and the nodes are specified to have **3** degrees-of-freedom (two translations and a rotation).

.. tabs::

   .. tab:: Tcl

      .. code-block:: tcl

         # Remove existing model
         wipe

         # Create ModelBuilder (with two-dimensions and 3 DOF/node)
         model BasicBuilder -ndm 2 -ndf 3

         # Create nodes & add to Domain
         #   command: node nodeId xCrd yCrd
         node  1    0.0   0.0
         node  2  360.0   0.0
         node  3  720.0   0.0
         node  4 1080.0   0.0
         node  5    0.0 162.0
         node  6  360.0 162.0
         node  7  720.0 162.0
         node  8 1080.0 162.0
         node  9    0.0 324.0
         node 10  360.0 324.0
         node 11  720.0 324.0
         node 12 1080.0 324.0
         node 13    0.0 486.0
         node 14  360.0 486.0
         node 15  720.0 486.0
         node 16 1080.0 486.0

         # Set the boundary conditions - command: fix nodeID xRestrnt? yRestrnt? rZRestrnt?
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

         # Create a Linear TimeSeries (load factor varies linearly with time)
         #   command: timeSeries Linear $tag
         timeSeries Linear 1

         # Create a Plain load pattern with the Linear TimeSeries
         #   command: pattern Plain $tag $timeSeriesTag { $loads }
         pattern Plain 1 1 {
             eleLoad -ele 13 14 15 -type -beamUniform -$w1
             eleLoad -ele 16 17 18 -type -beamUniform -$w2
             eleLoad -ele 19 20 21 -type -beamUniform -$w3
             load 18 0.0 -$P1 0.0
             load 19 0.0 -$P2 0.0
             load 20 0.0 -$P3 0.0
         }

   .. tab:: Python

      .. code-block:: python

         # Remove existing model
         ops.wipe()

         # Create ModelBuilder (with two-dimensions and 3 DOF/node)
         ops.model('BasicBuilder', '-ndm', 2, '-ndf', 3)

         # Create nodes & add to Domain
         #   command: node(nodeId, xCrd, yCrd)
         ops.node(1, 0.0, 0.0)
         ops.node(2, 360.0, 0.0)
         ops.node(3, 720.0, 0.0)
         ops.node(4, 1080.0, 0.0)
         ops.node(5, 0.0, 162.0)
         ops.node(6, 360.0, 162.0)
         ops.node(7, 720.0, 162.0)
         ops.node(8, 1080.0, 162.0)
         ops.node(9, 0.0, 324.0)
         ops.node(10, 360.0, 324.0)
         ops.node(11, 720.0, 324.0)
         ops.node(12, 1080.0, 324.0)
         ops.node(13, 0.0, 486.0)
         ops.node(14, 360.0, 486.0)
         ops.node(15, 720.0, 486.0)
         ops.node(16, 1080.0, 486.0)

         # Set the boundary conditions - command: fix(nodeID, xRestrnt, yRestrnt, rZRestrnt)
         ops.fix(1, 1, 1, 1)
         ops.fix(2, 1, 1, 1)
         ops.fix(3, 1, 1, 1)
         ops.fix(4, 1, 1, 1)

         # Define geometric transformations for beam-column elements
         ops.geomTransf('Linear', 1)  # beams
         ops.geomTransf('PDelta', 2)  # columns

         # Define elastic sections - command: section('Elastic', secTag, E, A, Iz)
         E = 29000.0
         ops.section('Elastic', 1, E, 75.6, 3400.0)  # W14X257
         ops.section('Elastic', 2, E, 91.4, 4330.0)  # W14X311
         ops.section('Elastic', 3, E, 34.7, 5900.0)  # W33X118
         ops.section('Elastic', 4, E, 34.2, 4930.0)  # W30X116
         ops.section('Elastic', 5, E, 20.1, 1830.0)  # W24X68

         # Define beam integrations - command: beamIntegration('Lobatto', tag, secTag, numIntgrPts)
         np = 5
         ops.beamIntegration('Lobatto', 1, 1, np)  # W14X257
         ops.beamIntegration('Lobatto', 2, 2, np)  # W14X311
         ops.beamIntegration('Lobatto', 3, 3, np)  # W33X118
         ops.beamIntegration('Lobatto', 4, 4, np)  # W30X116
         ops.beamIntegration('Lobatto', 5, 5, np)  # W24X68

         # Define elements
         # Create force-based beam-column elements
         #   command: element('forceBeamColumn', eleID, node1, node2, geomTransfTag, integrationTag)

         # Define the Columns
         ops.element('forceBeamColumn', 1, 1, 5, 2, 1)     # W14X257
         ops.element('forceBeamColumn', 2, 5, 9, 2, 1)     # W14X257
         ops.element('forceBeamColumn', 3, 9, 13, 2, 1)    # W14X257
         ops.element('forceBeamColumn', 4, 2, 6, 2, 2)     # W14X311
         ops.element('forceBeamColumn', 5, 6, 10, 2, 2)    # W14X311
         ops.element('forceBeamColumn', 6, 10, 14, 2, 2)   # W14X311
         ops.element('forceBeamColumn', 7, 3, 7, 2, 2)     # W14X311
         ops.element('forceBeamColumn', 8, 7, 11, 2, 2)    # W14X311
         ops.element('forceBeamColumn', 9, 11, 15, 2, 2)   # W14X311
         ops.element('forceBeamColumn', 10, 4, 8, 2, 1)    # W14X257
         ops.element('forceBeamColumn', 11, 8, 12, 2, 1)   # W14X257
         ops.element('forceBeamColumn', 12, 12, 16, 2, 1)  # W14X257

         # Define the Beams
         ops.element('forceBeamColumn', 13, 5, 6, 1, 3)    # W33X118
         ops.element('forceBeamColumn', 14, 6, 7, 1, 3)    # W33X118
         ops.element('forceBeamColumn', 15, 7, 8, 1, 3)    # W33X118
         ops.element('forceBeamColumn', 16, 9, 10, 1, 4)   # W30X116
         ops.element('forceBeamColumn', 17, 10, 11, 1, 4)  # W30X116
         ops.element('forceBeamColumn', 18, 11, 12, 1, 4)  # W30X116
         ops.element('forceBeamColumn', 19, 13, 14, 1, 5)  # W24X68
         ops.element('forceBeamColumn', 20, 14, 15, 1, 5)  # W24X68
         ops.element('forceBeamColumn', 21, 15, 16, 1, 5)  # W24X68

         # Define the gravity column
         #   elastic columns with moment releases at both ends ('-release', 3) and the PDelta
         #   transformation of the frame columns, axial stiffness 3 times a W14X311 column

         # gravity column nodes, placed one bay to the right of the frame
         ops.node(17, 1440.0, 0.0)
         ops.node(18, 1440.0, 162.0)
         ops.node(19, 1440.0, 324.0)
         ops.node(20, 1440.0, 486.0)

         # fix the base; with moments released there is no rotational stiffness at the other
         # gravity column nodes, so fix their rotation
         ops.fix(17, 1, 1, 1)
         ops.fix(18, 0, 0, 1)
         ops.fix(19, 0, 0, 1)
         ops.fix(20, 0, 0, 1)

         # create the elements
         #   command: element('elasticBeamColumn', eleID, node1, node2, A, E, Iz, geomTransfTag, '-release', relCode)
         Agc = 3 * 91.4
         Igc = 3 * 4330.0
         ops.element('elasticBeamColumn', 22, 17, 18, Agc, E, Igc, 2, '-release', 3)
         ops.element('elasticBeamColumn', 23, 18, 19, Agc, E, Igc, 2, '-release', 3)
         ops.element('elasticBeamColumn', 24, 19, 20, Agc, E, Igc, 2, '-release', 3)

         # tie gravity column to the frame - command: equalDOF(retainedNode, constrainedNode, dof)
         ops.equalDOF(8, 18, 1)
         ops.equalDOF(12, 19, 1)
         ops.equalDOF(16, 20, 1)

         # Define loads for Gravity Analysis
         # ---------------------------------

         # Create a Linear TimeSeries (load factor varies linearly with time)
         #   command: timeSeries('Linear', tag)
         ops.timeSeries('Linear', 1)

         # Create a Plain load pattern with the Linear TimeSeries
         #   command: pattern('Plain', tag, timeSeriesTag)
         ops.pattern('Plain', 1, 1)
         ops.eleLoad('-ele', 13, 14, 15, '-type', '-beamUniform', -w1)
         ops.eleLoad('-ele', 16, 17, 18, '-type', '-beamUniform', -w2)
         ops.eleLoad('-ele', 19, 20, 21, '-type', '-beamUniform', -w3)
         ops.load(18, 0.0, -P1, 0.0)
         ops.load(19, 0.0, -P2, 0.0)
         ops.load(20, 0.0, -P3, 0.0)

Analysis - Gravity Load
************************

We now show the commands to perform the gravity load analysis. A single step of LoadControl is used to get us to the desired load level. Although the elements are elastic, the PDelta transformation on the columns makes the response geometrically nonlinear, so a Newton algorithm with a NormDispIncr convergence test is used. The equations are formed using a banded system, so the System is BandSPD. The equations are numbered using the RCM (Reverse Cuthill-McKee) numberer, and the constraints are represented with a Plain constraint handler.

.. tabs::

   .. tab:: Tcl

      .. code-block:: tcl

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

   .. tab:: Python

      .. code-block:: python

         # Create the system of equation, a SPD using a band storage scheme
         ops.system('BandSPD')

         # Create the DOF numberer, the reverse Cuthill-McKee algorithm
         ops.numberer('RCM')

         # Create the constraint handler, a Plain handler is used as homo constraints
         ops.constraints('Plain')

         # Create the integration scheme, the LoadControl scheme using steps of 1.0
         ops.integrator('LoadControl', 1.0)

         # Create the convergence test and the solution algorithm, a Newton algorithm
         ops.test('NormDispIncr', 1.0e-10, 6)
         ops.algorithm('Newton')

         # create the analysis object
         ops.analysis('Static')

Perform the Gravity Analysis
*****************************

After the objects for the model and analysis have been defined we now perform the analysis.

.. tabs::

   .. tab:: Tcl

      .. code-block:: tcl

         analyze 1

   .. tab:: Python

      .. code-block:: python

         ops.analyze(1)

Print Information to Screen to Check Results
*********************************************

In addition to using recorders, it is possible to print output to the screen: in Tcl using the **print** and **puts** commands, in Python using **printModel** and the Python **print** function. We use the **reactions** command to have the domain compute the nodal reactions and the **nodeReaction** command to return the reactions at the individual nodes as a list. The values are then obtained from these lists, using the **lindex** command in Tcl and indexing in Python.

.. tabs::

   .. tab:: Tcl

      .. code-block:: tcl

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

   .. tab:: Python

      .. code-block:: python

         # invoke command to determine nodal reactions
         ops.reactions()

         # nodeReaction command returns nodal reactions for specified node in a list
         rxns = [ops.nodeReaction(nd) for nd in (1, 2, 3, 4, 17)]

         inputedFy = -(frameFrac + gravFrac) * (Load1 + Load2 + Load3)  # loads added in negative Fy direction
         computedFx = sum(r[0] for r in rxns)
         computedFy = sum(r[1] for r in rxns)

         print('\nEqilibrium Check After Gravity:')
         print(f'SumX: Inputed: 0.0 + Computed: {computedFx} = {0.0 + computedFx}')
         print(f'SumY: Inputed: {inputedFy} + Computed: {computedFy} = {inputedFy + computedFy}')

Add Lateral Loads
******************

Now we prepare to add the lateral loads to the model. First we **set the gravity loads constant**, i.e. we do not want them changing as we apply more loads to the model, and reset the time (load factor) in the domain to 0.0. Then we create a second load pattern with nodal loads. These are reference loads: they define the distribution of the lateral load over the height of the building. The load factor applied to them is determined by the analysis.

.. tabs::

   .. tab:: Tcl

      .. code-block:: tcl

         # set gravity loads constant and time in domain to 0.0
         loadConst -time 0.0

         timeSeries Linear 2
         pattern Plain 2 2 {
             load 13 220.0 0.0 0.0
             load  9 180.0 0.0 0.0
             load  5  90.0 0.0 0.0
         }

   .. tab:: Python

      .. code-block:: python

         # set gravity loads constant and time in domain to 0.0
         ops.loadConst('-time', 0.0)

         ops.timeSeries('Linear', 2)
         ops.pattern('Plain', 2, 2)
         ops.load(13, 220.0, 0.0, 0.0)
         ops.load(9, 180.0, 0.0, 0.0)
         ops.load(5, 90.0, 0.0, 0.0)

Output Specification
*********************

We create an element recorder to record the forces in the bottom story columns, and two node recorders: one recording the horizontal displacement of the roof and one recording the horizontal reactions at the base. The **-time** option adds the time in the domain, which for this analysis is the load factor, as the first column. The base shear is the sum of the reactions, and together with the roof displacement it can be used to plot the pushover curve.

.. tabs::

   .. tab:: Tcl

      .. code-block:: tcl

         recorder Element -file EleForces.out -ele 1 4 7 10 forces
         recorder Node -file RoofDisp.out -time -node 16 -dof 1 disp
         recorder Node -file BaseShear.out -time -node 1 2 3 4 17 -dof 1 reaction

   .. tab:: Python

      .. code-block:: python

         ops.recorder('Element', '-file', 'EleForces.out', '-ele', 1, 4, 7, 10, 'forces')
         ops.recorder('Node', '-file', 'RoofDisp.out', '-time', '-node', 16, '-dof', 1, 'disp')
         ops.recorder('Node', '-file', 'BaseShear.out', '-time', '-node', 1, 2, 3, 4, 17, '-dof', 1, 'reaction')

Perform the Pushover Analysis
******************************

For the pushover analysis we change the integrator to a **DisplacementControl** integrator. At each step this integrator determines the load factor that results in the horizontal displacement at the roof (node 16, dof 1) increasing by **dU**. The other analysis objects defined for the gravity analysis are still used. The analysis is performed one step at a time inside a **while** loop. After each step the roof drift ratio (the horizontal roof displacement divided by the building height, in %) is computed, and the loop exits when it reaches the target drift of 2%, or if the analysis fails (the **analyze** command returns a non-zero value).

.. tabs::

   .. tab:: Tcl

      .. code-block:: tcl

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

   .. tab:: Python

      .. code-block:: python

         # change the integrator to displacement control, roof node 16 dof 1 in increments of dU
         dU = 0.1
         ops.integrator('DisplacementControl', 16, 1, dU)

         # perform analysis steps until the roof drift reaches the target drift
         H = 486.0           # building height
         targetDrift = 2.0   # target roof drift in %
         roofDrift = 0.0
         ok = 0
         while ok == 0 and roofDrift < targetDrift:
             ok = ops.analyze(1)
             roofDrift = ops.nodeDisp(16, 1) / H * 100.0

         if ok != 0:
             print(f'\nPushover Analysis FAILED at roof drift {roofDrift:.4f} %')
         else:
             print(f'\nPushover Analysis Completed: roof drift {roofDrift:.4f} %, load factor {ops.getLoadFactor(2):.4f}')

Print Information to Screen to Check Results
*********************************************

The equilibrium check is repeated. The applied lateral load is now the sum of the reference lateral loads times the load factor of the pattern, obtained with the **getLoadFactor** command.

.. tabs::

   .. tab:: Tcl

      .. code-block:: tcl

         reactions

         set node1Rxn [nodeReaction 1]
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

   .. tab:: Python

      .. code-block:: python

         ops.reactions()

         rxns = [ops.nodeReaction(nd) for nd in (1, 2, 3, 4, 17)]

         inputedFx = ops.getLoadFactor(2) * (220.0 + 180.0 + 90.0)  # reference lateral loads times load factor
         computedFx = sum(r[0] for r in rxns)
         computedFy = sum(r[1] for r in rxns)

         print('\nEqilibrium Check After Pushover:')
         print(f'SumX: Inputed: {inputedFx} + Computed: {computedFx} = {inputedFx + computedFx}')
         print(f'SumY: Inputed: {inputedFy} + Computed: {computedFy} = {inputedFy + computedFy}')

         # print ele information for columns at base
         ops.printModel('-ele', 1, 4, 7, 10)

Results
**********

When you run the script, you should see the following printed to the screen:

.. tabs::

   .. tab:: Tcl

      .. code-block:: none

                 OpenSees -- Open System For Earthquake Engineering Simulation
                         Pacific Earthquake Engineering Research Center
                Version 3.8.1 64-Bit (8e63ec6792e4387e4a9836d3c89caf68148ff963)

              (c) Copyright 1999-2016 The Regents of the University of California
                                      All Rights Reserved
          (Copyright and Disclaimer @ http://www.berkeley.edu/OpenSees/copyright.html)

         Eqilibrium Check After Gravity:
         SumX: Inputed: 0.0 + Computed: 9.250412935646324e-13 = 9.250412935646324e-13
         SumY: Inputed: -1670.0 + Computed: 1670.0 = 0.0

         Pushover Analysis Completed: roof drift 2.0146 %, load factor 4.2543

         Eqilibrium Check After Pushover:
         SumX: Inputed: 2084.6050366411096 + Computed: -2084.6050366411096 = 0.0
         SumY: Inputed: -1670.0 + Computed: 1670.0 = 0.0

         Element: 1 Type: ForceBeamColumn2d         Connected Nodes: 1 5
                 Number of Sections: 5        Mass density: 0
         Lobatto
                 End 1 Forces (P V M): -482.637 432.005 46421.5
                 End 2 Forces (P V M): 482.637 -432.005 23563.4

         Element: 4 Type: ForceBeamColumn2d         Connected Nodes: 2 6
                 Number of Sections: 5        Mass density: 0
         Lobatto
                 End 1 Forces (P V M): 204.295 641.582 63197.8
                 End 2 Forces (P V M): -204.295 -641.582 40738.5

         Element: 7 Type: ForceBeamColumn2d         Connected Nodes: 3 7
                 Number of Sections: 5        Mass density: 0
         Lobatto
                 End 1 Forces (P V M): 110.437 626.551 61804.1
                 End 2 Forces (P V M): -110.437 -626.551 39697.2

         Element: 10 Type: ForceBeamColumn2d         Connected Nodes: 4 8
                 Number of Sections: 5        Mass density: 0
         Lobatto
                 End 1 Forces (P V M): 585.406 413.843 44056.6
                 End 2 Forces (P V M): -585.406 -413.843 22986

   .. tab:: Python

      .. code-block:: none

         Eqilibrium Check After Gravity:
         SumX: Inputed: 0.0 + Computed: 9.249302712621699e-13 = 9.249302712621699e-13
         SumY: Inputed: -1670.0 + Computed: 1670.0 = 0.0

         Pushover Analysis Completed: roof drift 2.0146 %, load factor 4.2543

         Eqilibrium Check After Pushover:
         SumX: Inputed: 2084.6050366411096 + Computed: -2084.6050366411096 = 0.0
         SumY: Inputed: -1670.0 + Computed: 1670.0 = 0.0

         Element: 1 Type: ForceBeamColumn2d         Connected Nodes: 1 5
                 Number of Sections: 5        Mass density: 0
         Lobatto
                 End 1 Forces (P V M): -482.637 432.005 46421.5
                 End 2 Forces (P V M): 482.637 -432.005 23563.4

         Element: 4 Type: ForceBeamColumn2d         Connected Nodes: 2 6
                 Number of Sections: 5        Mass density: 0
         Lobatto
                 End 1 Forces (P V M): 204.295 641.582 63197.8
                 End 2 Forces (P V M): -204.295 -641.582 40738.5

         Element: 7 Type: ForceBeamColumn2d         Connected Nodes: 3 7
                 Number of Sections: 5        Mass density: 0
         Lobatto
                 End 1 Forces (P V M): 110.437 626.551 61804.1
                 End 2 Forces (P V M): -110.437 -626.551 39697.2

         Element: 10 Type: ForceBeamColumn2d         Connected Nodes: 4 8
                 Number of Sections: 5        Mass density: 0
         Lobatto
                 End 1 Forces (P V M): 585.406 413.843 44056.6
                 End 2 Forces (P V M): -585.406 -413.843 22986
