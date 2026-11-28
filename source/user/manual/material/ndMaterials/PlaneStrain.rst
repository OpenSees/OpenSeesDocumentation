.. _PlaneStrainMaterial:

PlaneStrain Material
********************

.. tabs::

   .. tab:: Tcl

      .. function:: nDMaterial PlaneStrain $matTag $threeDTag

   .. tab:: Python

      .. code-block:: python

         ops.nDMaterial('PlaneStrain', matTag, threeDTag)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $matTag, |integer|, unique nD material tag
   $threeDTag, |integer|, tag of a previously defined three-dimensional nD material


.. rubric:: Discussion

This command is used to construct a PlaneStrain material, a wrapper that converts a three-dimensional nD material into a plane strain material, by static condensation: the stress components that must be zero in the plane strain (:math:`\varepsilon_{33} = \varepsilon_{23} = \varepsilon_{31} = 0`) state are condensed out by iterating on the corresponding strain components. Any three-dimensional nD material can be used.

.. note::

   #. Use it with plane strain elements, e.g. a quad with the PlaneStrain type.
   #. As the condensed strain components are zero, no iteration is needed: the plane strain components of the three-dimensional response are used directly.

.. admonition:: Example:

   The following example converts the elastic isotropic material **1** into a plane strain material.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            nDMaterial ElasticIsotropic 1 3000.0 0.2
            nDMaterial PlaneStrain 2 1

      .. tab:: Python

         .. code-block:: python

            ops.nDMaterial('ElasticIsotropic', 1, 3000.0, 0.2)
            ops.nDMaterial('PlaneStrain', 2, 1)

Code Developed by: Ed Love
