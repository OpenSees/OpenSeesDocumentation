.. _elasticFrameDynamicExample:

Elastic Frame Dynamic Example
-----------------------------

Introduction
*************

.. figure:: figures/ElasticFrameDynamic.png
  :align: center
  :figclass: align-center

This example uses the same three story, three bay elastic frame, with the same gravity column, as the :ref:`Elastic Frame Pushover Example <elasticFramePushoverExample>`. The force-based beam-column elements of the frame now use fiber sections, made of an elastic material, in place of the elastic sections. Instead of applying static lateral loads, the frame, after the gravity loads have been applied, is subjected to a ground motion: the 1940 Imperial Valley (El Centro, 180 component) record, applied at the base with a uniform excitation pattern. An eigenvalue analysis is used to determine the periods of the structure and the coefficients for Rayleigh damping, and a transient analysis is then performed using the Newmark method.

The complete scripts are available here: :download:`ElasticFrameTransient.tcl <exampleScripts/ElasticFrameTransient.tcl>` **(Tcl)** and :download:`ElasticFrameTransient.py <exampleScripts/ElasticFrameTransient.py>` **(Python)**. They need the ground motion record :download:`IELC180.AT2 <exampleScripts/IELC180.AT2>` and, for Tcl, the procedure :download:`ReadRecord.tcl <exampleScripts/ReadRecord.tcl>`, placed in the same folder as the script.

.. note::
   #. All lines that begin with **#** are comments. They are ignored by the interpreter but are useful for documenting the code.
   #. For brevity it is possible to put a comment after a command by using the **;** to signify the end of the command (Tcl).
   #. The whole script is shown below, in the order in which it appears in the file, split into sections. The model and the gravity analysis are taken from the :ref:`Elastic Frame Pushover Example <elasticFramePushoverExample>`.

Parameters
**********

Before we build the model we set some parameters using variables and expression evaluation: PI, the gravitational constant g, the floor loads, and the number of bays in the orthogonal direction, **numOrthogBays**. From these we compute the floor masses, the distributed loads on the frame beams, and the loads on the gravity column. The loads are split between the frame beams and the gravity column as in the :ref:`Elastic Frame Pushover Example <elasticFramePushoverExample>`. As the frame is one of the two frames resisting the lateral load, it carries half the mass of each floor, which is divided equally between the four nodes of the floor. For the dynamic analysis we also set the name of the ground motion record, the damping ratio, and the two modes in which this damping ratio is specified (see :ref:`Rayleigh Damping <elasticFrameDynamic-rayleigh>` below). In Tcl we use the **set** and **expr** commands; in Python these are ordinary variable assignments, and the **math** module and the OpenSees module are imported first.

.. tabs::

   .. tab:: Tcl

      .. code-block:: tcl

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

   .. tab:: Python

      .. code-block:: python

         import math
         import openseespy.opensees as ops

         #
         # set some parameters
         #

         PI = 2.0 * math.asin(1.0)
         g = 386.4
         ft = 12.0
         Load1 = 1185.0
         Load2 = 1185.0
         Load3 = 970.0
         numOrthogBays = 4   # bays in orthogonal direction, the frame is on the building perimeter
         record = 'IELC180'  # ElCentro Motion
         zeta = 0.02         # 2% damping
         modeI = 1           # first mode damping pinned to (mode 1)
         modeJ = 3           # second mode damping pinned to (mode 3)

         # set floor masses: frame is 1 of 2 lateral frames so carries half the floor mass
         m1 = 0.5 * Load1 / (4 * g)  # 4 nodes per floor
         m2 = 0.5 * Load2 / (4 * g)
         m3 = 0.5 * Load3 / (4 * g)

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

Model
*****

The nodes are created, with the floor masses assigned to the nodes of each floor. The masses are needed for the eigenvalue and the dynamic analysis. The nodes at the base are fixed, and the geometric transformations are defined: PDelta for the columns and Linear for the beams.

.. note::
    Because the model is planar and is comprised of beam-column elements, the spatial dimension of the mesh (``ndm``) is specified as **2** and the nodes are specified to have **3** degrees-of-freedom (two translations and a rotation).

.. tabs::

   .. tab:: Tcl

      .. code-block:: tcl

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

   .. tab:: Python

      .. code-block:: python

         # ------------------------------
         # Start of model generation
         # ------------------------------

         # Remove existing model
         ops.wipe()

         # Create ModelBuilder (with two-dimensions and 3 DOF/node)
         ops.model('BasicBuilder', '-ndm', 2, '-ndf', 3)

         # Create nodes & add to Domain - command: node(nodeId, xCrd, yCrd, '-mass', massX, massY, massRz)
         # NOTE: mass is optional
         ops.node(1, 0.0, 0.0)
         ops.node(2, 360.0, 0.0)
         ops.node(3, 720.0, 0.0)
         ops.node(4, 1080.0, 0.0)
         ops.node(5, 0.0, 162.0, '-mass', m1, m1, 0.0)
         ops.node(6, 360.0, 162.0, '-mass', m1, m1, 0.0)
         ops.node(7, 720.0, 162.0, '-mass', m1, m1, 0.0)
         ops.node(8, 1080.0, 162.0, '-mass', m1, m1, 0.0)
         ops.node(9, 0.0, 324.0, '-mass', m2, m2, 0.0)
         ops.node(10, 360.0, 324.0, '-mass', m2, m2, 0.0)
         ops.node(11, 720.0, 324.0, '-mass', m2, m2, 0.0)
         ops.node(12, 1080.0, 324.0, '-mass', m2, m2, 0.0)
         ops.node(13, 0.0, 486.0, '-mass', m3, m3, 0.0)
         ops.node(14, 360.0, 486.0, '-mass', m3, m3, 0.0)
         ops.node(15, 720.0, 486.0, '-mass', m3, m3, 0.0)
         ops.node(16, 1080.0, 486.0, '-mass', m3, m3, 0.0)

         # Set the boundary conditions - command: fix(nodeID, xRestrnt, yRestrnt, rZRestrnt)
         ops.fix(1, 1, 1, 1)
         ops.fix(2, 1, 1, 1)
         ops.fix(3, 1, 1, 1)
         ops.fix(4, 1, 1, 1)

         # Define geometric transformations for beam-column elements
         ops.geomTransf('Linear', 1)  # beams
         ops.geomTransf('PDelta', 2)  # columns

Fiber Sections
**************

In the :ref:`Elastic Frame Pushover Example <elasticFramePushoverExample>` the sections of the force-based elements were elastic sections, defined by the area and moment of inertia of each steel shape. Here they are :ref:`fiber sections <FiberSection>`. A fiber section is made up of fibers, each with a location, an area and a :ref:`uniaxial material <uniaxialMaterial>`. The section response is obtained by integrating the fiber stresses over the section. The material used here is an :ref:`Elastic uniaxial material <Elastic>`, so the frame is still elastic. Replacing it with a nonlinear material, such as :ref:`Steel02 <steel02>`, is all that is needed for the frame to yield.

The fibers of a section are created with commands that follow the **section Fiber** command; in Tcl they are placed inside the braces of that command, in Python they follow the **section** command. Two of these commands are used here:

* :ref:`patch <patchCommand>` **rect** creates the fibers of a rectangular region. The region is given by two opposite corners, I and J, and it is divided into ``numSubdivY`` fibers in the y direction and ``numSubdivZ`` in the z direction. It is used for each flange, with 4 fibers through the thickness of the flange.
* :ref:`fiber <fiberCommand>` creates a single fiber at a given location with a given area. It is used for the web, which is made up of 8 fibers.

As the model is two dimensional, only the y coordinates of the fibers (the y axis of the section is in the direction of the depth of the shape) affect the response, and so a single fiber is used across the width of each flange.

Because the same commands are needed for each of the five steel shapes, they are placed in a procedure (Tcl) or function (Python), **WSection2D**, that creates the fiber section of a wide flange shape given its depth ``d``, flange width ``bf``, flange thickness ``tf``, web thickness ``tw``, and the numbers of flange and web fibers. The fibers of the W14X257 section are shown in panel (d) of the figure at the top of this page. As the fillets between the flanges and the web are not included, the areas and moments of inertia of the fiber sections are 0.3 to 2% smaller than the tabulated values used in the elastic sections of the pushover example.

.. tabs::

   .. tab:: Tcl

      .. code-block:: tcl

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

   .. tab:: Python

      .. code-block:: python

         # Define the material - command: uniaxialMaterial('Elastic', matTag, E)
         E = 29000.0
         ops.uniaxialMaterial('Elastic', 1, E)


         # Define a function to create a fiber section for a wide flange (W) shape:
         #   the flanges are created with patch rect commands, nff fibers through the thickness
         #   the web is created with nfw individual fiber commands
         #   the local y axis is in the direction of the depth d, z in the direction of the width bf
         #   in 2d there is only bending about the z-z axis, so the z location of a fiber does not
         #   matter and fibers are only needed at z = 0: one fiber across the width of each flange
         def WSection2D(secTag, matTag, d, bf, tf, tw, nff, nfw):
             y1 = d / 2.0       # y of the outside of the flanges
             y2 = y1 - tf       # y of the inside of the flanges
             z1 = bf / 2.0
             hw = d - 2.0 * tf  # height of the web
             Aw = hw * tw / nfw  # area of each web fiber
             ops.section('Fiber', secTag)
             # flanges - command: patch('rect', matTag, numSubdivY, numSubdivZ, yI, zI, yJ, zJ)
             ops.patch('rect', matTag, nff, 1, y2, -z1, y1, z1)
             ops.patch('rect', matTag, nff, 1, -y1, -z1, -y2, z1)
             # web - command: fiber(yLoc, zLoc, area, matTag)
             for i in range(nfw):
                 y = -y2 + (i + 0.5) * hw / nfw
                 ops.fiber(y, 0.0, Aw, matTag)


         # Define the fiber sections - command: WSection2D(secTag, matTag, d, bf, tf, tw, nff, nfw)
         WSection2D(1, 1, 16.4, 16.0, 1.89, 1.18, 4, 8)     # W14X257
         WSection2D(2, 1, 17.1, 16.2, 2.26, 1.41, 4, 8)     # W14X311
         WSection2D(3, 1, 32.9, 11.5, 0.740, 0.550, 4, 8)   # W33X118
         WSection2D(4, 1, 30.0, 10.5, 0.850, 0.565, 4, 8)   # W30X116
         WSection2D(5, 1, 23.7, 8.97, 0.585, 0.415, 4, 8)   # W24X68

Elements, Gravity Loads and Gravity Analysis
********************************************

The rest of the model, the gravity loads and the gravity analysis are the same as in the :ref:`Elastic Frame Pushover Example <elasticFramePushoverExample>`, where they are explained in more detail:

* A Lobatto integration rule with five integration points is defined for each section, and the frame members are force-based beam-column elements.
* The gravity column, with moments released at both ends, is tied to the frame at each floor with **equalDOF** commands.
* A load pattern with the distributed gravity loads on the frame beams and the nodal loads on the gravity column is created.
* The gravity analysis is performed in one step, using a Newton algorithm (the PDelta transformation makes the response geometrically nonlinear).
* The gravity loads are then held constant with **loadConst**, which also resets the time in the domain to 0.0, so that the ground motion starts at time 0.0 with the gravity loads in place.

.. tabs::

   .. tab:: Tcl

      .. code-block:: tcl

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

   .. tab:: Python

      .. code-block:: python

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

         # ---------------------------------
         # Create Analysis for Gravity Loads
         # ---------------------------------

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

         # ---------------------------------
         # Perform Gravity Analysis
         # ---------------------------------

         ops.analyze(1)

         # ----------------------------------------------------
         # set gravity loads constant and time in domain to 0.0
         # ----------------------------------------------------

         ops.loadConst('-time', 0.0)

.. _elasticFrameDynamic-rayleigh:

Rayleigh Damping
****************

Damping is modeled with Rayleigh damping, in which the damping matrix is a combination of the mass and stiffness matrices, :math:`C = \alpha_M M + \beta_K K`. The two coefficients are chosen so that the damping ratio is :math:`\zeta` in modes :math:`i` and :math:`j`:

.. math::

   \alpha_M = \frac{2 \zeta \omega_i \omega_j}{\omega_i + \omega_j}, \qquad \beta_K = \frac{2 \zeta}{\omega_i + \omega_j}

The circular frequencies :math:`\omega = \sqrt{\lambda}` are obtained from the eigenvalues :math:`\lambda` returned by the **eigen** command. The **rayleigh** command takes four coefficients, ``rayleigh $alphaM $betaK $betaKinit $betaKcomm``; here the stiffness proportional part uses the last committed stiffness (the fourth argument). The periods :math:`T = 2 \pi / \omega` are also printed.

.. tabs::

   .. tab:: Tcl

      .. code-block:: tcl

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

   .. tab:: Python

      .. code-block:: python

         # ----------------------------------
         # Determine Rayleigh Damping Factors
         # ----------------------------------

         eigenValues = ops.eigen(5)
         wI = math.sqrt(eigenValues[modeI - 1])
         wJ = math.sqrt(eigenValues[modeJ - 1])
         alphaM = zeta * 2.0 * wI * wJ / (wI + wJ)
         betaK = zeta * 2.0 / (wI + wJ)
         ops.rayleigh(alphaM, 0.0, 0.0, betaK)

         print('\nEigenvalues:')
         for i, eigenValue in enumerate(eigenValues):
             print(f'T{i+1} = {2*PI/math.sqrt(eigenValue)}')

Dynamic Loads - Uniform Excitation
**********************************

The ground motion record is in the PEER strong motion database format: a few header lines, one of which gives the number of points and the time step, followed by the acceleration values in units of g. The procedure **ReadRecord** reads the header to obtain the time step ``dT`` and the number of points ``nPts``, and writes the acceleration values alone to the file ``IELC180.acc``. In Tcl the procedure is in the file ``ReadRecord.tcl``, which is loaded with the **source** command; in Python an equivalent function, **ReadRecord**, is defined just before it is used.

A **Path** time series is then created from the values in the file. As the values are in units of g, the series is given a **-factor** of g so that the accelerations are in in/sec\ :sup:`2`. A **UniformExcitation** load pattern applies this acceleration to the base of the structure in the horizontal direction (direction **1**).

.. tabs::

   .. tab:: Tcl

      .. code-block:: tcl

         #
         # Define Dynamic Loads - Uniform Excitation
         #

         source ReadRecord.tcl
         ReadRecord $record.AT2  $record.acc dT nPts

         # the record is in units of g, so it is scaled by g to get in/sec^2
         timeSeries Path 2 -filePath $record.acc -dt $dT -factor $g
         pattern UniformExcitation  2 1 -accel 2

   .. tab:: Python

      .. code-block:: python

         #
         # Define Dynamic Loads - Uniform Excitation
         #

         def ReadRecord(inFilename, outFilename):
             """Read a PEER strong motion record (old SMD or new NGA format), write the
             acceleration values to outFilename, and return (dt, nPts)."""
             dt = 0.0
             nPts = 0
             with open(inFilename, 'r') as inFile, open(outFilename, 'w') as outFile:
                 inHeader = True
                 for line in inFile:
                     words = line.replace(',', ' ').split()
                     if len(words) == 0:
                         continue
                     if not inHeader:
                         outFile.write(line)
                     elif words[0] == 'NPTS=':
                         # old SMD format: NPTS=  4000, DT= .01000 SEC
                         nPts = int(words[1])
                         dt = float(words[words.index('DT=') + 1])
                         inHeader = False
                     elif words[-1] == 'DT' and len(words) >= 4:
                         # new NGA format: 3930 0.00500 NPTS, DT
                         nPts = int(words[0])
                         dt = float(words[1])
                         inHeader = False
             return dt, nPts


         dT, nPts = ReadRecord(record + '.AT2', record + '.acc')

         # the record is in units of g, so it is scaled by g to get in/sec^2
         ops.timeSeries('Path', 2, '-filePath', record + '.acc', '-dt', dT, '-factor', g)
         ops.pattern('UniformExcitation', 2, 1, '-accel', 2)

.. note::
   With a **UniformExcitation** pattern the equations of motion are written in terms of displacements, velocities and accelerations **relative** to the ground. The displacements and accelerations reported by the nodes are therefore relative values.

Output Specification
********************

Three node recorders are created, at one node on each floor and at the base (nodes 13, 9, 5 and 1). The first records the displacements, the second the horizontal relative accelerations. In the third, the **-timeSeries** option adds the ground acceleration given by time series 2 to the relative accelerations, so that the total (absolute) accelerations are recorded. The **-time** option writes the time in the first column of each file.

.. tabs::

   .. tab:: Tcl

      .. code-block:: tcl

         #
         # create a recorder
         #

         recorder Node -time -file disp.out -node 13 9 5 1 -dof 1 2 3 disp
         recorder Node -time -file relAccel.out -node 13 9 5 1 -dof 1 accel
         recorder Node -time -file totalAccel.out -timeSeries 2 -node 13 9 5 1 -dof 1 accel

   .. tab:: Python

      .. code-block:: python

         #
         # create a recorder
         #

         ops.recorder('Node', '-time', '-file', 'disp.out', '-node', 13, 9, 5, 1, '-dof', 1, 2, 3, 'disp')
         ops.recorder('Node', '-time', '-file', 'relAccel.out', '-node', 13, 9, 5, 1, '-dof', 1, 'accel')
         ops.recorder('Node', '-time', '-file', 'totalAccel.out', '-timeSeries', 2, '-node', 13, 9, 5, 1, '-dof', 1, 'accel')

Analysis - Transient
********************

As we are moving from a static to a transient analysis, the analysis objects of the gravity analysis are first removed with **wipeAnalysis**. The new analysis uses a Newmark integrator with :math:`\gamma = 0.5` and :math:`\beta = 0.25` (the average acceleration method, which is unconditionally stable), a Newton algorithm with a NormUnbalance convergence test, and a general banded system of equations.

.. tabs::

   .. tab:: Tcl

      .. code-block:: tcl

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

   .. tab:: Python

      .. code-block:: python

         #
         # Create the transient Analysis
         #

         # wipeAnalysis first as moving from static to transient
         ops.wipeAnalysis()

         ops.system('BandGeneral')
         ops.constraints('Plain')
         ops.test('NormUnbalance', 1.0e-6, 10)
         ops.algorithm('Newton')
         ops.numberer('RCM')
         ops.integrator('Newmark', 0.5, 0.25)  # Newmark average acceleration
         ops.analysis('Transient')

Perform the Transient Analysis
******************************

The analysis is performed one step at a time, with the time step of the record, for the number of points in the record. After each step the horizontal displacement of the roof (node 13) is obtained with **nodeDisp** and its peak value, and the time at which it occurs, are kept. If a step fails, the loop is stopped.

.. tabs::

   .. tab:: Tcl

      .. code-block:: tcl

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

   .. tab:: Python

      .. code-block:: python

         #
         # Perform the Transient Analysis
         #

         # analyze one step at a time, keeping track of the peak roof displacement
         maxDisp = 0.0
         tMax = 0.0
         for i in range(nPts):
             if ops.analyze(1, dT) != 0:
                 print(f'analysis failed at time {ops.getTime()}')
                 break
             u = abs(ops.nodeDisp(13, 1))
             if u > maxDisp:
                 maxDisp = u
                 tMax = ops.getTime()

         print(f'\nPeak roof displacement: {maxDisp} at time {tMax}')

         ops.wipe()

Results
**********

When you run the script, you should see the following printed to the screen:

.. tabs::

   .. tab:: Tcl

      .. code-block:: none

         Eigenvalues:
         T1 = 0.7349635966350484
         T2 = 0.24976094772279878
         T3 = 0.13657596702895192
         T4 = 0.1112138736790265
         T5 = 0.09299146165968965

         Peak roof displacement: 4.264476177384333 at time 2.710000

   .. tab:: Python

      .. code-block:: none

         Eigenvalues:
         T1 = 0.7349635966350545
         T2 = 0.24976094772279903
         T3 = 0.13657596702895197
         T4 = 0.11121387367902655
         T5 = 0.0929914616596897

         Peak roof displacement: 4.264476177384334 at time 2.709999999999986

The periods are computed after the gravity loads have been applied, so they include the effect of the axial forces in the frame columns and the gravity column on the stiffness, through the PDelta transformation of the columns. The peak roof displacement of 4.26 in is a roof drift of 0.88% of the 486 in height. The time histories of the displacements and accelerations are in the files ``disp.out``, ``relAccel.out`` and ``totalAccel.out``.

The first column of ``disp.out`` is the time, and the next three columns are the displacements (dofs 1, 2 and 3) of the roof node 13. The horizontal roof displacement is therefore in the second column. It can be plotted, for example, in Python with:

.. code-block:: python

   import numpy as np
   import matplotlib.pyplot as plt

   data = np.loadtxt('disp.out')
   plt.plot(data[:, 0], data[:, 1])
   plt.xlabel('Time (sec)')
   plt.ylabel('Roof displacement (in)')
   plt.show()

.. figure:: figures/ElasticFrameRoofDisp.png
  :align: center
  :figclass: align-center

  Horizontal displacement of the roof (node 13) during the El Centro ground motion.

The largest response occurs in the first few seconds of the record, during the strong shaking. The structure then continues to vibrate at about its first period (0.73 sec), with the amplitude decreasing slowly because of the 2% damping and the continuing, weaker, ground motion. Strictly, the displacement does not start at zero, because the gravity loads alone displace node 13 horizontally by 0.009 in: the beam end moments bend the exterior columns, so node 13, at the left end of the roof, moves slightly inward. Node 16, at the right end of the roof, moves by about the same amount in the opposite direction, so this is not a sway of the frame.
