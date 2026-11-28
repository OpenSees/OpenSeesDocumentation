.. _eleNodes:

eleNodes Command
****************

This command returns the tags of the nodes of an element.

.. tabs::

   .. tab:: Tcl

      .. function:: eleNodes $eleTag

   .. tab:: Python

      .. code-block:: python

         nodeTags = ops.eleNodes(eleTag)

.. csv-table:: 
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $eleTag, |integer|, tag of the element

.. admonition:: Example:

   The following example sets the variable **nodes** to the tags of the nodes of element **1**.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            set nodes [eleNodes 1]

      .. tab:: Python

         .. code-block:: python

            nodes = ops.eleNodes(1)

Code Developed by: |fmk|
