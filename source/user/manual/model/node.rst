.. _node:

node Command
************

This command is used to construct a Node object and add it to the domain. It assigns coordinates to the node and, optionally, nodal masses and initial displacement and velocity values.

.. tabs::

   .. tab:: Tcl

      .. function:: node $nodeTag (ndm $coords) <-ndf $ndf> <-mass (ndf $massValues)> <-disp (ndf $dispValues)> <-vel (ndf $velValues)>

   .. tab:: Python

      .. code-block:: python

         ops.node(nodeTag, *coords, '-ndf', ndf, '-mass', *massValues, '-disp', *dispValues, '-vel', *velValues)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $nodeTag, |integer|, unique tag identifying node
   $coords,  |listFloat|,  **ndm** nodal coordinates
   $ndf, |integer|, number of degrees-of-freedom at the node. Overrides the default **ndf** set in the **model** command. (optional)
   $massValues, |listFloat|, **ndf** nodal mass values (optional)
   $dispValues, |listFloat|, **ndf** initial displacement values (optional)
   $velValues, |listFloat|, **ndf** initial velocity values (optional)

.. note::

   In Tcl the ``-ndf`` option, if used, must come immediately after the coordinates.

.. admonition:: Example:

   The following example adds two nodes to the domain, where the last **model** command specified an **ndm** of **2** and an **ndf** of **3**. The two nodes have tags **3** and **4**. Node **3** is located at coordinates (168.0, 0.0) and node **4** at (168.0, 144.0). Node **4** is assigned a mass of (10.0, 10.0, 0.0).

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            model Basic -ndm 2 -ndf 3
            node 3 168.0 0.0
            node 4 168.0 144.0 -mass 10.0 10.0 0.0

      .. tab:: Python

         .. code-block:: python

            ops.model('basic', '-ndm', 2, '-ndf', 3)
            ops.node(3, 168.0, 0.0)
            ops.node(4, 168.0, 144.0, '-mass', 10.0, 10.0, 0.0)

Code Developed by: |fmk|
