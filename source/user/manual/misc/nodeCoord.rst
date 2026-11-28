.. _nodeCoord:

nodeCoord Command
*****************

This command returns the coordinates of a node.

.. tabs::

   .. tab:: Tcl

      .. function:: nodeCoord $nodeTag <$dim>

   .. tab:: Python

      .. code-block:: python

         crd = ops.nodeCoord(nodeTag, dim)

.. csv-table:: 
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $nodeTag, |integer|, tag of the node
   $dim, |integer|, "coordinate direction (1 through **ndm**) (optional: default = all)"

.. note::

   If **$dim** is given, the command returns a single value. Otherwise it returns a list of the coordinate for every direction at the node.

.. admonition:: Example:

   The following example sets the variable **crd** to the coordinate of the node with tag **nodeTag** in the **1** direction, and **crdAll** to all its coordinates.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            set crd [nodeCoord $nodeTag 1]
            set crdAll [nodeCoord $nodeTag]

      .. tab:: Python

         .. code-block:: python

            crd = ops.nodeCoord(nodeTag, 1)
            crdAll = ops.nodeCoord(nodeTag)

Code Developed by: |fmk|
