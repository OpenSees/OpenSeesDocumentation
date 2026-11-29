Basic Truss Example
-------------------

Introduction
*************

.. figure:: figures/Truss.png
  :align: center
  :figclass: align-center

This example is of a linear-elastic three bar truss, as shown in the top figure, subject to static loads. The model has four nodes, labelled **1** through **4**, and three elements, labelled **1** through **3**. Nodes **1**, **2** ,and **3** are fixed and loads of **100kip** and **-50kip** are imposed at node **4**. The elements all have a Young's modulus of **3000ksi**, elements **2** and **3** have an area of **5in^2** and element **1** an area of **10in^2**.

The complete scripts are available here: :download:`Truss.tcl <exampleScripts/Truss.tcl>` **(Tcl)** and :download:`Truss.py <exampleScripts/Truss.py>` **(Python)**.

.. note::
    Because the model is planar and is comprised of truss elements, the spatial dimension of the mesh (``ndm``) will be specified as **2** and the nodes will only be specified to have **2** degrees-of-freedom.

Model Definition
*****************

.. tabs::

   .. tab:: Tcl

      .. code-block:: tcl

         # units: kip, in

         # Remove existing model
         wipe

         # Create ModelBuilder (with two-dimensions and 2 DOF/node)
         model BasicBuilder -ndm 2 -ndf 2

         # Create nodes
         # ------------
         # Create nodes & add to Domain - command: node nodeId xCrd yCrd
         node 1   0.0  0.0
         node 2 144.0  0.0
         node 3 168.0  0.0
         node 4  72.0 96.0

         # Set the boundary conditions - command: fix nodeID xResrnt? yRestrnt?
         fix 1 1 1
         fix 2 1 1
         fix 3 1 1

         # Define materials for truss elements
         # -----------------------------------
         # Create Elastic material prototype - command: uniaxialMaterial Elastic matID E
         uniaxialMaterial Elastic 1 3000

         #
         # Define elements
         #

         # Create truss elements - command: element truss trussID node1 node2 A matID
         element Truss 1 1 4 10.0 1
         element Truss 2 2 4 5.0 1
         element Truss 3 3 4 5.0 1

         # Define loads
         # ------------
         #

         # create a Linear TimeSeries with a tag of 1
         timeSeries Linear 1

         # Create a Plain load pattern associated with the TimeSeries,
         # command: pattern Plain $patternTag $timeSeriesTag { load commands }

         pattern Plain 1 1 {
             # Create the nodal load - command: load nodeID xForce yForce
             load 4 100 -50
         }

   .. tab:: Python

      .. code-block:: python

         import openseespy.opensees as ops

         # units: kip, in

         # Remove existing model
         ops.wipe()

         # Create ModelBuilder (with two-dimensions and 2 DOF/node)
         ops.model('BasicBuilder', '-ndm', 2, '-ndf', 2)

         # Create nodes
         # ------------
         # Create nodes & add to Domain - command: node(nodeId, xCrd, yCrd)
         ops.node(1, 0.0, 0.0)
         ops.node(2, 144.0, 0.0)
         ops.node(3, 168.0, 0.0)
         ops.node(4, 72.0, 96.0)

         # Set the boundary conditions - command: fix(nodeID, xRestrnt, yRestrnt)
         ops.fix(1, 1, 1)
         ops.fix(2, 1, 1)
         ops.fix(3, 1, 1)

         # Define materials for truss elements
         # -----------------------------------
         # Create Elastic material prototype - command: uniaxialMaterial('Elastic', matID, E)
         ops.uniaxialMaterial('Elastic', 1, 3000)

         #
         # Define elements
         #

         # Create truss elements - command: element('Truss', trussID, node1, node2, A, matID)
         ops.element('Truss', 1, 1, 4, 10.0, 1)
         ops.element('Truss', 2, 2, 4, 5.0, 1)
         ops.element('Truss', 3, 3, 4, 5.0, 1)

         # Define loads
         # ------------
         #

         # create a Linear TimeSeries with a tag of 1
         ops.timeSeries('Linear', 1)

         # Create a Plain load pattern associated with the TimeSeries,
         # command: pattern('Plain', patternTag, timeSeriesTag)
         ops.pattern('Plain', 1, 1)

         # Create the nodal load - command: load(nodeID, xForce, yForce)
         ops.load(4, 100, -50)

Analysis
**********

We will now show the commands to perform a static analysis using a linear solution algorithm. The model is linear, so we use a solution Algorithm of type Linear. Even though the solution is linear, we have to select a procedure for applying the load which is called an Integrator. For this problem, a LoadControl integrator advances the solution. The equations are formed using a banded system so the System is BandSPD, banded symmetric positive definite. This is a good choice for most small size models. The equations have to be numbered so the widely used RCM (Reverse Cuthill-McKee) numberer is used. The constraints are most easily represented with a Plain constraint handler. Once all the components of an analysis are defined, the Analysis object itself is created. For this problem, a Static Analysis object is used. 

.. tabs::

   .. tab:: Tcl

      .. code-block:: tcl

         # Create the system of equation
         system BandSPD

         # Create the DOF numberer, the reverse Cuthill-McKee algorithm
         numberer RCM

         # Create the constraint handler, a Plain handler is used as homo constraints
         constraints Plain

         # Create the integration scheme, the LoadControl scheme using steps of 1.0
         integrator LoadControl 1.0

         # Create the solution algorithm, a Linear algorithm is created
         algorithm Linear

         # create the analysis object
         analysis Static

   .. tab:: Python

      .. code-block:: python

         # Create the system of equation
         ops.system('BandSPD')

         # Create the DOF numberer, the reverse Cuthill-McKee algorithm
         ops.numberer('RCM')

         # Create the constraint handler, a Plain handler is used as homo constraints
         ops.constraints('Plain')

         # Create the integration scheme, the LoadControl scheme using steps of 1.0
         ops.integrator('LoadControl', 1.0)

         # Create the solution algorithm, a Linear algorithm is created
         ops.algorithm('Linear')

         # create the analysis object
         ops.analysis('Static')

Output Specification
***********************
For this analysis, we will record the displacement at node 4, and all the element forces expressed both in the global coordinate system and the local system. 

.. tabs::

   .. tab:: Tcl

      .. code-block:: tcl

         # create a Recorder object for the nodal displacements at node 4
         recorder Node -file example.out -time -node 4 -dof 1 2 disp

         # create a Recorder for element forces, one for global system and the other for local system
         recorder Element -file eleGlobal.out -time -ele 1 2 3 forces
         recorder Element -file eleLocal.out  -time -ele 1 2 3 basicForces

   .. tab:: Python

      .. code-block:: python

         # create a Recorder object for the nodal displacements at node 4
         ops.recorder('Node', '-file', 'example.out', '-time', '-node', 4, '-dof', 1, 2, 'disp')

         # create a Recorder for element forces, one for global system and the other for local system
         ops.recorder('Element', '-file', 'eleGlobal.out', '-time', '-ele', 1, 2, 3, 'forces')
         ops.recorder('Element', '-file', 'eleLocal.out', '-time', '-ele', 1, 2, 3, 'basicForces')

Perform The Analysis
***********************
After the objects for the model, analysis and output has been defined we now perform the analysis. 

.. tabs::

   .. tab:: Tcl

      .. code-block:: tcl

         analyze 1

   .. tab:: Python

      .. code-block:: python

         ops.analyze(1)

Print Information to Screen
****************************
In addition to using recorders, it is possible to print output to the screen: in Tcl using the **print** and **puts** commands, in Python using **printModel** and the Python **print** function. 

.. tabs::

   .. tab:: Tcl

      .. code-block:: tcl

         puts "node 4 displacement: [nodeDisp 4]"
         print node 4
         print ele

   .. tab:: Python

      .. code-block:: python

         print(f'node 4 displacement: {ops.nodeDisp(4)}')
         ops.printModel('node', 4)
         ops.printModel('ele')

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

         node 4 displacement:              0.53009277713228375450            -0.17789363846931768864

          Node: 4
                 Coordinates  : 72 96
                 Disps: 0.530093 -0.177894
                 Velocities   : 0 0
                  unbalanced Load: 100 -50
                 ID : 0 1

         Element: 1 type: Truss  iNode: 1 jNode: 4 Area: 10 Mass/Length: 0 cMass: 0
                  strain: 0.00146451 axial load: 43.9352
                  unbalanced load: -26.3611 -35.1482 26.3611 35.1482
                  Material:
         Element: 2 type: Truss  iNode: 2 jNode: 4 Area: 5 Mass/Length: 0 cMass: 0
                  strain: -0.00383642 axial load: -57.5463
                  unbalanced load: -34.5278 46.0371 34.5278 -46.0371
                  Material:
         Element: 3 type: Truss  iNode: 3 jNode: 4 Area: 5 Mass/Length: 0 cMass: 0
                  strain: -0.00368743 axial load: -55.3114
                  unbalanced load: -39.1111 39.1111 39.1111 -39.1111
                  Material:

   .. tab:: Python

      .. code-block:: none

         node 4 displacement: [0.5300927771322838, -0.1778936384693177]

          Node: 4
                 Coordinates  : 72 96
                 Disps: 0.530093 -0.177894
                 Velocities   : 0 0
                  unbalanced Load: 100 -50
                 ID : 0 1

         Element: 1 type: Truss  iNode: 1 jNode: 4 Area: 10 Mass/Length: 0 cMass: 0
                  strain: 0.00146451 axial load: 43.9352
                  unbalanced load: -26.3611 -35.1482 26.3611 35.1482
                  Material:
         Element: 2 type: Truss  iNode: 2 jNode: 4 Area: 5 Mass/Length: 0 cMass: 0
                  strain: -0.00383642 axial load: -57.5463
                  unbalanced load: -34.5278 46.0371 34.5278 -46.0371
                  Material:
         Element: 3 type: Truss  iNode: 3 jNode: 4 Area: 5 Mass/Length: 0 cMass: 0
                  strain: -0.00368743 axial load: -55.3114
                  unbalanced load: -39.1111 39.1111 39.1111 -39.1111
                  Material:
