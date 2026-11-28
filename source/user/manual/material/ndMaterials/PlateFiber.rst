.. _PlateFiberMaterial:

PlateFiber Material
*******************

.. tabs::

   .. tab:: Tcl

      .. function:: nDMaterial PlateFiber $matTag $threeDTag

   .. tab:: Python

      .. code-block:: python

         ops.nDMaterial('PlateFiber', matTag, threeDTag)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $matTag, |integer|, unique nD material tag
   $threeDTag, |integer|, tag of a previously defined three-dimensional nD material


.. rubric:: Discussion

This command is used to construct a PlateFiber material, a wrapper that converts a three-dimensional nD material into a plate fiber material, by static condensation: the stress components that must be zero in the plate fiber (:math:`\sigma_{33} = 0`) state are condensed out by iterating on the corresponding strain components. Any three-dimensional nD material can be used.

.. note::

   #. Use it with the PlateFiber and LayeredShell sections of shell elements.

.. admonition:: Example:

   The following example converts the elastic isotropic material **1** into a plate fiber material.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            nDMaterial ElasticIsotropic 1 3000.0 0.2
            nDMaterial PlateFiber 2 1

      .. tab:: Python

         .. code-block:: python

            ops.nDMaterial('ElasticIsotropic', 1, 3000.0, 0.2)
            ops.nDMaterial('PlateFiber', 2, 1)

Code Developed by: Ed Love
