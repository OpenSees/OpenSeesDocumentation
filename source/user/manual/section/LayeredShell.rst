.. _LayeredShell:

LayeredShell Section
********************

.. tabs::

   .. tab:: Tcl

      .. function:: section LayeredShell $secTag $nLayers $matTag1 $thick1 $matTag2 $thick2 ... $matTagN $thickN

      .. function:: section LayeredShell $secTag $nLayers $matTag $thickness

   .. tab:: Python

      .. code-block:: python

         ops.section('LayeredShell', secTag, nLayers, matTag1, thick1, matTag2, thick2, ..., matTagN, thickN)
         ops.section('LayeredShell', secTag, nLayers, matTag, thickness)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $secTag, |integer|, unique section tag
   $nLayers, |integer|, "number of layers, at least 3"
   $matTag1 $thick1 ..., |list|, "the nD material tag and the thickness of each layer, from bottom to top"
   $matTag $thickness, |list|, "second form: a single nD material for all the layers, and the total thickness, divided equally among the layers"


.. rubric:: Discussion

This command is used to construct a layered shell section [1]_, for shell elements such as ShellMITC4 and ShellDKGQ. The response is obtained by integrating the response of nD materials, in a plate fiber stress state, over the layers through the thickness. It is typically used for reinforced concrete walls and slabs: the concrete layers use a plate fiber concrete material, and the reinforcement is smeared into layers of equivalent thickness, e.g. with the PlateRebar material.

.. note::

   #. The nD materials must provide a plate fiber stress state, e.g. **PlateFiber** wrappers of three-dimensional materials, or **PlateRebar** for the reinforcement.
   #. Element recorder responses: **force**, **deformation**, and **fiber $layer ...**, the response of the material of a layer.

.. admonition:: Example:

   The following example defines a 10 in. thick elastic section with three layers, then the same with five equal layers, in kip and inch units.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            nDMaterial ElasticIsotropic 1 3000.0 0.2
            nDMaterial PlateFiber 2 1
            section LayeredShell 1 3 2 3.0 2 4.0 2 3.0
            section LayeredShell 2 5 2 10.0

      .. tab:: Python

         .. code-block:: python

            ops.nDMaterial('ElasticIsotropic', 1, 3000.0, 0.2)
            ops.nDMaterial('PlateFiber', 2, 1)
            ops.section('LayeredShell', 1, 3, 2, 3.0, 2, 4.0, 2, 3.0)
            ops.section('LayeredShell', 2, 5, 2, 10.0)

.. [1] Lu, X., Lu, X.Z., Guan, H. and Ye, L.P. "Collapse Simulation of Reinforced Concrete High-Rise Building Induced by Extreme Earthquakes", Earthquake Engineering and Structural Dynamics, 42(5), 705-723, 2013.

Code Developed by: Yuli Huang and Xinzheng Lu, Tsinghua University
