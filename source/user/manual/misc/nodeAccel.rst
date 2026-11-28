.. _nodeAccel:

nodeAccel Command
*****************

This command returns the current acceleration of a node.

.. tabs::

   .. tab:: Tcl

      .. function:: nodeAccel $nodeTag <$dof>

   .. tab:: Python

      .. code-block:: python

         accel = ops.nodeAccel(nodeTag, dof)

.. csv-table:: 
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $nodeTag, |integer|, tag of the node
   $dof, |integer|, "degree-of-freedom at the node (1 through **ndf**) (optional: default = all)"

.. note::

   If **$dof** is given, the command returns a single value. Otherwise it returns a list of the acceleration for every degree-of-freedom at the node.

.. admonition:: Example:

   The following example sets the variable **accel** to the acceleration of the node with tag **nodeTag** in the **1** degree-of-freedom, and **accelAll** to all its accelerations.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            set accel [nodeAccel $nodeTag 1]
            set accelAll [nodeAccel $nodeTag]

      .. tab:: Python

         .. code-block:: python

            accel = ops.nodeAccel(nodeTag, 1)
            accelAll = ops.nodeAccel(nodeTag)

Code Developed by: |fmk|
