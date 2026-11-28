.. _FluidSolidPorous:

FluidSolidPorous Material
*************************

.. tabs::

   .. tab:: Tcl

      .. function:: nDMaterial FluidSolidPorous $matTag $nd $soilMatTag $combinedBulkModul <$pa>

   .. tab:: Python

      .. code-block:: python

         ops.nDMaterial('FluidSolidPorous', matTag, nd, soilMatTag, combinedBulkModul, <pa>)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $matTag, |integer|, unique nD material tag
   $nd, |integer|, "number of dimensions: 2 for plane strain, 3 for 3D"
   $soilMatTag, |integer|, tag of the nD material of the solid (soil) phase
   $combinedBulkModul, |float|, "undrained combined bulk modulus, Bc, approximately Bf / n, where Bf is the bulk modulus of the fluid (about 2.2e6 kPa for water) and n the initial porosity"
   $pa, |float|, "atmospheric pressure (optional: default = 101 kPa)"


.. rubric:: Discussion

This command is used to construct a FluidSolidPorous material, which couples the responses of a solid (soil) phase, defined by any nD material, and a fluid phase, linear-elastic in volumetric strain, to simulate saturated porous media under fully undrained conditions.

.. note::

   #. The material has an elastic stage, for the application of gravity, and a plastic stage, set with the **updateMaterialStage** command.

.. admonition:: Example:

   The following example combines the soil material **1** with water, in kPa units, for a porosity of 0.4.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            nDMaterial PressureIndependMultiYield 1 2 1.8 6.0e4 3.0e5 40.0 0.1
            nDMaterial FluidSolidPorous 2 2 1 5.5e6

      .. tab:: Python

         .. code-block:: python

            ops.nDMaterial('PressureIndependMultiYield', 1, 2, 1.8, 6.0e4, 3.0e5, 40.0, 0.1)
            ops.nDMaterial('FluidSolidPorous', 2, 2, 1, 5.5e6)

Code Developed by: Zhaohui Yang and Ahmed Elgamal, UC San Diego
