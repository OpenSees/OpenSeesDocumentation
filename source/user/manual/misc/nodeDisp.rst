.. _nodeDisp:

nodeDisp Command
****************

This command returns the current displacement of a node.

.. tabs::

   .. tab:: Tcl

      .. function:: nodeDisp $nodeTag <$dof>

   .. tab:: Python

      .. code-block:: python

         disp = ops.nodeDisp(nodeTag, dof)

.. csv-table:: 
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $nodeTag, |integer|, tag of the node
   $dof, |integer|, "degree-of-freedom at the node (1 through **ndf**) (optional: default = all)"

.. note::

   If **$dof** is given, the command returns a single value. Otherwise it returns a list of the displacement for every degree-of-freedom at the node.

.. admonition:: Example 1:

   The following example sets the variable **disp** to the displacement of the node with tag **nodeTag** in the **1** degree-of-freedom, and **dispAll** to all its displacements.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            set disp [nodeDisp $nodeTag 1]
            set dispAll [nodeDisp $nodeTag]

      .. tab:: Python

         .. code-block:: python

            disp = ops.nodeDisp(nodeTag, 1)
            dispAll = ops.nodeDisp(nodeTag)

.. admonition:: Example 2: Pushover analysis

   A common use of **nodeDisp** is to control a loop of analysis steps. The following example runs a pushover analysis, with a **DisplacementControl** integrator, until the displacement of node **3** in the **1** degree-of-freedom reaches **maxU**. If a step fails to converge with the Newton algorithm, it is tried again with the modified Newton algorithm using the initial stiffness and more iterations, before going back to Newton for the next step. The loop stops when the displacement reaches **maxU**, after the step that passes it, or when a step fails with both algorithms.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            set maxU 15.0;          # maximum displacement
            set currentDisp 0.0
            set ok 0

            while {$ok == 0 && $currentDisp < $maxU} {
                set ok [analyze 1]

                # if the analysis fails, try initial tangent iteration
                if {$ok != 0} {
                    puts "regular Newton failed .. trying an initial stiffness for this step"
                    test NormDispIncr 1.0e-12 1000
                    algorithm ModifiedNewton -initial
                    set ok [analyze 1]
                    test NormDispIncr 1.0e-12 10
                    algorithm Newton
                }

                set currentDisp [nodeDisp 3 1]
            }

      .. tab:: Python

         .. code-block:: python

            maxU = 15.0          # maximum displacement
            currentDisp = 0.0
            ok = 0

            while ok == 0 and currentDisp < maxU:
                ok = ops.analyze(1)

                # if the analysis fails, try initial tangent iteration
                if ok != 0:
                    print('regular Newton failed .. trying an initial stiffness for this step')
                    ops.test('NormDispIncr', 1.0e-12, 1000)
                    ops.algorithm('ModifiedNewton', '-initial')
                    ok = ops.analyze(1)
                    ops.test('NormDispIncr', 1.0e-12, 10)
                    ops.algorithm('Newton')

                currentDisp = ops.nodeDisp(3, 1)

Code Developed by: |fmk|
