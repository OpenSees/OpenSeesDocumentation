.. _UniaxialSection:

Uniaxial Section
****************

.. tabs::

   .. tab:: Tcl

      .. function:: section Uniaxial $secTag $matTag $code

   .. tab:: Python

      .. code-block:: python

         ops.section('Uniaxial', secTag, matTag, code)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $secTag, |integer|, unique section tag
   $matTag, |integer|, tag of the uniaxial material
   $code, |string|, "the response component the material is assigned to"


.. rubric:: Discussion

This command is used to construct a section with a single response component, whose force-deformation response is that of a uniaxial material, e.g. a moment-curvature relationship.

The response codes are **P** (axial force), **Mz** (moment about the local z axis), **My** (moment about the local y axis), **Vy** (shear along y), **Vz** (shear along z) and **T** (torsion).

.. note::

   #. **Generic1D** is another name for this section.

.. admonition:: Example:

   The following example defines a section whose moment-curvature response about the local z axis is given by material **3**.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            section Uniaxial 1 3 Mz

      .. tab:: Python

         .. code-block:: python

            ops.section('Uniaxial', 1, 3, 'Mz')

Code Developed by: |mhs|
