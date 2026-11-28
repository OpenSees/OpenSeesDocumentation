.. _nodeVel:

nodeVel Command
***************

This command returns the current velocity of a node.

.. tabs::

   .. tab:: Tcl

      .. function:: nodeVel $nodeTag <$dof>

   .. tab:: Python

      .. code-block:: python

         vel = ops.nodeVel(nodeTag, dof)

.. csv-table:: 
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $nodeTag, |integer|, tag of the node
   $dof, |integer|, "degree-of-freedom at the node (1 through **ndf**) (optional: default = all)"

.. note::

   If **$dof** is given, the command returns a single value. Otherwise it returns a list of the velocity for every degree-of-freedom at the node.

.. admonition:: Example:

   The following example sets the variable **vel** to the velocity of the node with tag **nodeTag** in the **1** degree-of-freedom, and **velAll** to all its velocities.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            set vel [nodeVel $nodeTag 1]
            set velAll [nodeVel $nodeTag]

      .. tab:: Python

         .. code-block:: python

            vel = ops.nodeVel(nodeTag, 1)
            velAll = ops.nodeVel(nodeTag)

Code Developed by: |fmk|
