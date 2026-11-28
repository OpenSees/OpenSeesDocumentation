.. _PlateRebar:

PlateRebar Material
*******************

.. tabs::

   .. tab:: Tcl

      .. function:: nDMaterial PlateRebar $matTag $uniTag $angle

   .. tab:: Python

      .. code-block:: python

         ops.nDMaterial('PlateRebar', matTag, uniTag, angle)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $matTag, |integer|, unique nD material tag
   $uniTag, |integer|, tag of a previously defined uniaxial material for the reinforcement
   $angle, |float|, "orientation of the reinforcement, in degrees: 0 along the local x axis (transverse), 90 along the local y axis (longitudinal)"


.. rubric:: Discussion

This command is used to construct a PlateRebar material, a plate fiber material for a layer of reinforcing bars, smeared into a layer of equivalent thickness, with the uniaxial response of the bars in the given direction. It is used with the :ref:`LayeredShell <LayeredShell>` section for reinforced concrete walls and slabs: the thickness of the layer is the area of the bars per unit width.

.. admonition:: Example:

   The following example defines vertical and horizontal reinforcement layers with the steel material **1**.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            uniaxialMaterial Steel02 1 60.0 29000.0 0.01 18.0 0.925 0.15
            nDMaterial PlateRebar 2 1 90.0
            nDMaterial PlateRebar 3 1 0.0

      .. tab:: Python

         .. code-block:: python

            ops.nDMaterial('Steel02', 1, 60.0, 29000.0, 0.01, 18.0, 0.925, 0.15)
            ops.nDMaterial('PlateRebar', 2, 1, 90.0)
            ops.nDMaterial('PlateRebar', 3, 1, 0.0)

Code Developed by: Yuli Huang and Xinzheng Lu, Tsinghua University
