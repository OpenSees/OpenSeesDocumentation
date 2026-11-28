.. _getNodeTags:

getNodeTags Command
********************

This command returns a list of the tags of all the nodes in the model, or of the nodes of a mesh.

.. tabs::

   .. tab:: Tcl

      .. function:: getNodeTags <-mesh $meshTag>

   .. tab:: Python

      .. code-block:: python

         tags = ops.getNodeTags('-mesh', meshTag)

.. csv-table:: 
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $meshTag, |integer|, "return only the nodes of the mesh with this tag (optional: default = all nodes)"

.. admonition:: Example:

   The following example sets the variable **tags** to the tags of all the nodes in the model, and prints them.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            set tags [getNodeTags]
            puts $tags

      .. tab:: Python

         .. code-block:: python

            tags = ops.getNodeTags()
            print(tags)

Code Developed by: |fmk|
