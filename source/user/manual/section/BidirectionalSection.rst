.. _BidirectionalSection:

Bidirectional Section
*********************

.. tabs::

   .. tab:: Tcl

      .. function:: section Bidirectional $secTag $E $sigY $Hiso $Hkin <$code1 $code2>

   .. tab:: Python

      .. code-block:: python

         ops.section('Bidirectional', secTag, E, sigY, Hiso, Hkin, <code1, code2>)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $secTag, |integer|, unique section tag
   $E, |float|, elastic modulus
   $sigY, |float|, yield stress (force)
   $Hiso, |float|, isotropic hardening modulus
   $Hkin, |float|, kinematic hardening modulus
   $code1 $code2, |string|, "the two response components (optional: default = Vy and P)"


.. rubric:: Discussion

This command is used to construct a section with a bidirectional (coupled) elastoplastic response in two components, with a circular yield surface and combined isotropic and kinematic hardening. It is used, e.g., for the two shear directions of elastomeric or sliding bearings.

The response codes are **P** (axial force), **Mz** (moment about the local z axis), **My** (moment about the local y axis), **Vy** (shear along y), **Vz** (shear along z) and **T** (torsion).

.. admonition:: Example:

   The following example defines a bidirectional section for the shear response along y and z.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            section Bidirectional 1 1000.0 10.0 0.0 100.0 Vy Vz

      .. tab:: Python

         .. code-block:: python

            ops.section('Bidirectional', 1, 1000.0, 10.0, 0.0, 100.0, 'Vy', 'Vz')

Code Developed by: |mhs|
