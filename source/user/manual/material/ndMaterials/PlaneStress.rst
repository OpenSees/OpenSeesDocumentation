.. _PlaneStressMaterial:

PlaneStress Material
********************

.. tabs::

   .. tab:: Tcl

      .. function:: nDMaterial PlaneStress $matTag $threeDTag

   .. tab:: Python

      .. code-block:: python

         ops.nDMaterial('PlaneStress', matTag, threeDTag)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $matTag, |integer|, unique nD material tag
   $threeDTag, |integer|, tag of a previously defined three-dimensional nD material


.. rubric:: Discussion

This command is used to construct a PlaneStress material, a wrapper that converts a three-dimensional nD material into a plane stress material, by static condensation: the stress components that must be zero in the plane stress (:math:`\sigma_{33} = \sigma_{23} = \sigma_{31} = 0`) state are condensed out by iterating on the corresponding strain components. Any three-dimensional nD material can be used.

.. note::

   #. Use it with plane stress elements, e.g. a quad with the PlaneStress type, and with membrane sections.
   #. Materials formulated directly for plane stress, e.g. ElasticIsotropic, do not need the wrapper.

.. admonition:: Example:

   The following example converts the elastic isotropic material **1** into a plane stress material.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            nDMaterial ElasticIsotropic 1 3000.0 0.2
            nDMaterial PlaneStress 2 1

      .. tab:: Python

         .. code-block:: python

            ops.nDMaterial('ElasticIsotropic', 1, 3000.0, 0.2)
            ops.nDMaterial('PlaneStress', 2, 1)

Code Developed by: Ed Love
