.. _getEleTags:

getEleTags Command
*******************

This command returns a list of the tags of all the elements in the model, or of the elements of a mesh.

.. tabs::

   .. tab:: Tcl

      .. function:: getEleTags <-mesh $meshTag>

   .. tab:: Python

      .. code-block:: python

         tags = ops.getEleTags('-mesh', meshTag)

.. csv-table:: 
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $meshTag, |integer|, "return only the elements of the mesh with this tag (optional: default = all elements)"

.. admonition:: Example:

   The following example sets the variable **tags** to the tags of all the elements in the model, and prints them.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            set tags [getEleTags]
            puts $tags

      .. tab:: Python

         .. code-block:: python

            tags = ops.getEleTags()
            print(tags)

Code Developed by: |fmk|
