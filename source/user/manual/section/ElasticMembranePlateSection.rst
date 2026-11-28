.. _ElasticMembranePlateSection:

ElasticMembranePlateSection Section
***********************************

.. tabs::

   .. tab:: Tcl

      .. function:: section ElasticMembranePlateSection $secTag $E $nu $h <$rho> <$EpModifier>

   .. tab:: Python

      .. code-block:: python

         ops.section('ElasticMembranePlateSection', secTag, E, nu, h, <rho>, <EpModifier>)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $secTag, |integer|, unique section tag
   $E, |float|, elastic modulus
   $nu, |float|, Poisson ratio
   $h, |float|, thickness
   $rho, |float|, "mass density (optional: default = 0.0)"
   $EpModifier, |float|, "factor on the elastic modulus for the out-of-plane (plate bending) stiffness (optional: default = 1.0)"


.. rubric:: Discussion

This command is used to construct an elastic section for shell elements, with in-plane (membrane) stiffness and out-of-plane (plate bending) stiffness, e.g. for the ShellMITC4 and ShellDKGQ elements. **$EpModifier** can be used to reduce the bending stiffness, e.g. to account for cracking.

.. admonition:: Example:

   The following example defines a 10 in. thick concrete slab, in kip and inch units.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            section ElasticMembranePlateSection 1 3000.0 0.2 10.0

      .. tab:: Python

         .. code-block:: python

            ops.section('ElasticMembranePlateSection', 1, 3000.0, 0.2, 10.0)

Code Developed by: |fmk|
