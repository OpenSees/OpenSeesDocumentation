.. _PlateFiberSection:

PlateFiber Section
******************

.. tabs::

   .. tab:: Tcl

      .. function:: section PlateFiber $secTag $matTag $h <$integrationType>

   .. tab:: Python

      .. code-block:: python

         ops.section('PlateFiber', secTag, matTag, h, <integrationType>)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $secTag, |integer|, unique section tag
   $matTag, |integer|, "tag of the nD material, in plate fiber form"
   $h, |float|, thickness
   $integrationType, |string|, "integration through the thickness: Lobatto or Gauss (also Legendre) (optional: default = Lobatto)"


.. rubric:: Discussion

This command is used to construct a membrane-plate fiber section for shell elements. The response is obtained by integrating the response of an nD material through the thickness, at 5 points, using Gauss-Lobatto or Gauss-Legendre integration.

.. note::

   #. The nD material must provide a plate fiber stress state, e.g. a **PlateFiber** wrapper of a three-dimensional material, or **ElasticIsotropic**.
   #. For layered sections, e.g. reinforced concrete walls and slabs, use the :ref:`LayeredShell <LayeredShell>` section.

.. admonition:: Example:

   The following example defines a 10 in. thick section with material **2**.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            section PlateFiber 1 2 10.0

      .. tab:: Python

         .. code-block:: python

            ops.section('PlateFiber', 1, 2, 10.0)

Code Developed by: |fmk|
