.. _PlateFromPlaneStress:

PlateFromPlaneStress Material
*****************************

.. tabs::

   .. tab:: Tcl

      .. function:: nDMaterial PlateFromPlaneStress $matTag $planeStressTag $OutofPlaneModulus

   .. tab:: Python

      .. code-block:: python

         ops.nDMaterial('PlateFromPlaneStress', matTag, planeStressTag, OutofPlaneModulus)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $matTag, |integer|, unique nD material tag
   $planeStressTag, |integer|, tag of a previously defined plane stress nD material
   $OutofPlaneModulus, |float|, shear modulus for the out-of-plane shear stresses


.. rubric:: Discussion

This command is used to construct a PlateFromPlaneStress material, which builds a plate fiber material from a plane stress material: the in-plane response is that of the plane stress material, and the out-of-plane (transverse) shear response is linear-elastic, with the given shear modulus. It is used, e.g., for the concrete layers of a :ref:`LayeredShell <LayeredShell>` section, with a plane stress concrete material.

.. admonition:: Example:

   The following example builds a plate fiber material from the plane stress material **1**.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            nDMaterial ElasticIsotropic 1 3000.0 0.2
            nDMaterial PlateFromPlaneStress 2 1 1250.0

      .. tab:: Python

         .. code-block:: python

            ops.nDMaterial('ElasticIsotropic', 1, 3000.0, 0.2)
            ops.nDMaterial('PlateFromPlaneStress', 2, 1, 1250.0)

Code Developed by: Yuli Huang and Xinzheng Lu, Tsinghua University
