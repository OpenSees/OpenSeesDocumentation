.. _fixX:

fixX Command
************

This command is used to fix (constrain) degrees-of-freedom at all nodes whose x-coordinate is equal to a specified value, within a tolerance. It is a convenience command: it has the same effect as issuing a :ref:`fix` command for each of those nodes.

.. tabs::

   .. tab:: Tcl

      .. function:: fixX $xCoordinate (ndf $constrValues) <-tol $tol>

   .. tab:: Python

      .. code-block:: python

         ops.fixX(xCoordinate, *constrValues, '-tol', tol)

.. csv-table:: 
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $xCoordinate, |float|, x-coordinate of the nodes to be constrained
   $constrValues, |listInt|, "| **ndf** constraint values (0 or 1), one for each 
   | degree-of-freedom at the node.
   | 0 unconstrained (free)
   | 1 constrained (fixed)"
   $tol, |float|, "a node is constrained if its x-coordinate is within **tol** of $xCoordinate (optional: default = 1.0e-10)"

.. note::

   #. Only nodes that already exist in the domain are constrained, i.e. the **fixX** command must come after the :ref:`node` commands that create them.
   #. If a node has fewer degrees-of-freedom than the number of constraint values given, the extra values are ignored for that node.
   #. Degrees-of-freedom that are already constrained (by an earlier **fix**, **fixX**, **fixY** or **fixZ** command) are skipped without error.
   #. The constraints are added to the domain, are always active, and hold the degree-of-freedom at zero.

.. admonition:: Example:

   The following example, for a model with an **ndf** of **6**, fixes the three translational degrees-of-freedom at all nodes with an x-coordinate of **0.0**. The second command does the same with a looser tolerance of **1.0e-6**, to catch nodes whose coordinates were computed and so may contain round-off error.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            fixX 0.0 1 1 1 0 0 0
            fixX 0.0 1 1 1 0 0 0 -tol 1.0e-6

      .. tab:: Python

         .. code-block:: python

            ops.fixX(0.0, 1, 1, 1, 0, 0, 0)
            ops.fixX(0.0, 1, 1, 1, 0, 0, 0, '-tol', 1.0e-6)

Code Developed by: |fmk|
