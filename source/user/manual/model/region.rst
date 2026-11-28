.. _region:

region Command
**************

This command is used to label a group of nodes and/or elements as a region, so that they can be referred to together. Regions are used to assign Rayleigh damping or a damping object to part of the model, and to select the nodes or elements recorded by a recorder (the ``-region`` option of, e.g., the :ref:`nodeRecorder` and :ref:`elementRecorder`).

.. tabs::

   .. tab:: Tcl

      .. function:: region $regTag <-ele $ele1 $ele2 ...> <-eleOnly $ele1 $ele2 ...> <-eleRange $startEle $endEle> <-eleOnlyRange $startEle $endEle> <-node $node1 $node2 ...> <-nodeOnly $node1 $node2 ...> <-nodeRange $startNode $endNode> <-nodeOnlyRange $startNode $endNode> <-rayleigh $alphaM $betaK $betaKinit $betaKcomm> <-damp $dampTag>

   .. tab:: Python

      .. code-block:: python

         ops.region(regTag, '-ele', *eleTags, '-eleRange', startEle, endEle, '-node', *nodeTags, '-nodeRange', startNode, endNode, '-rayleigh', alphaM, betaK, betaKinit, betaKcomm, '-damp', dampTag)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $regTag, |integer|, unique tag among regions
   $ele1 $ele2 ..., |listInt|, "tags of the elements in the region (**-ele**, or **-eleOnly**)"
   $startEle $endEle, |integer|, "all elements with tags from startEle to endEle (**-eleRange**, or **-eleOnlyRange**)"
   $node1 $node2 ..., |listInt|, "tags of the nodes in the region (**-node**, or **-nodeOnly**)"
   $startNode $endNode, |integer|, "all nodes with tags from startNode to endNode (**-nodeRange**, or **-nodeOnlyRange**)"
   $alphaM $betaK $betaKinit $betaKcomm, |float|, "Rayleigh damping factors for the region: the factors of the mass, current stiffness, initial stiffness and last committed stiffness matrices (see the :ref:`rayleigh` command)"
   $dampTag, |integer|, "tag of a damping object (see :ref:`damping`) to assign to the elements of the region"

.. note::

   #. A region is defined either by its elements or by its nodes:

      * With **-ele** or **-eleRange**, the region also includes the nodes connected to the elements. With **-eleOnly** or **-eleOnlyRange** it includes only the elements.
      * With **-node** or **-nodeRange**, the region also includes the elements whose nodes are all in the region. With **-nodeOnly** or **-nodeOnlyRange** it includes only the nodes.

   #. Elements and nodes cannot both be used to define a region. If both are given, a warning is printed and only the elements are used.
   #. The element options can be combined with each other, e.g. ``-ele 1 5 -eleRange 10 15``, as can the node options.
   #. The nodes and elements must exist when the region is created.
   #. **-rayleigh** sets the Rayleigh damping factors of the elements of the region, and the mass-proportional factor of its nodes. A :ref:`rayleigh` command given later applies to the whole model, and replaces these factors.

.. admonition:: Example:

   The following example creates region **1**, made up of elements **1** and **5**, elements **10** to **15**, and the nodes connected to them, and region **2**, made up of nodes **2**, **4** and **6**, nodes **9** to **12**, and the elements connecting them, with stiffness-proportional Rayleigh damping.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            region 1 -ele 1 5 -eleRange 10 15
            region 2 -node 2 4 6 -nodeRange 9 12 -rayleigh 0.0 0.01 0.0 0.0

      .. tab:: Python

         .. code-block:: python

            ops.region(1, '-ele', 1, 5, '-eleRange', 10, 15)
            ops.region(2, '-node', 2, 4, 6, '-nodeRange', 9, 12, '-rayleigh', 0.0, 0.01, 0.0, 0.0)

Code Developed by: |fmk|
