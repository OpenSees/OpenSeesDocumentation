.. _ElasticSection:

Elastic Section
***************

.. tabs::

   .. tab:: Tcl

      .. function:: section Elastic $secTag $E $A $Iz <$G $alphaY>

      .. function:: section Elastic $secTag $E $A $Iz $Iy $G $J <$alphaY $alphaZ> <-Izy $Izy>

   .. tab:: Python

      .. code-block:: python

         ops.section('Elastic', secTag, E, A, Iz, <G, alphaY>)
         ops.section('Elastic', secTag, E, A, Iz, Iy, G, J, <alphaY, alphaZ>, <'-Izy', Izy>)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $secTag, |integer|, unique section tag
   $E, |float|, elastic modulus
   $A, |float|, cross-sectional area
   $Iz, |float|, second moment of area about the local z axis
   $Iy, |float|, "second moment of area about the local y axis (3D)"
   $G, |float|, "shear modulus (required in 3D; optional in 2D, with $alphaY)"
   $J, |float|, "torsional moment of inertia (3D)"
   $alphaY $alphaZ, |float|, "shear shape factors along the local y and z axes (optional)"
   $Izy, |float|, "product of inertia (3D, optional)"


.. rubric:: Discussion

This command is used to construct an elastic section. The first form is for 2D models, the second for 3D models. The section relates the axial force and bending moments, and in 3D the torsion, to the corresponding deformations:

.. math::

   P = EA \, \varepsilon, \quad M_z = EI_z \, \kappa_z, \quad M_y = EI_y \, \kappa_y, \quad T = GJ \, \theta

When the product of inertia is specified, the section computed bending moment :math:`M_z = E I_z \kappa_z + E I_zy \kappa_y` and :math:`M_y = E I_y \kappa_y + E I_zy \kappa_z`.

When the shear shape factors are given, the section also includes shear deformation, with shear stiffnesses :math:`\alpha_y G A` and :math:`\alpha_z G A`, e.g. for use with Timoshenko beam elements.

.. note::

   #. In 2D, **$G** and **$alphaY** must be given together; in 3D, **$alphaY** and **$alphaZ** must be given together.
   #. The section is linear-elastic. For an elastic element, the :ref:`elasticBeamColumn <elasticBeamColumn>` element can be used instead; the section is used with elements that need a section, e.g. force-based elements with an elastic interior in plastic hinge integration.

.. admonition:: Example:

   The following example defines a 2D elastic section, then a 3D one, in kip and inch units.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            section Elastic 1 29000.0 20.0 1000.0
            section Elastic 2 29000.0 20.0 1000.0 300.0 11200.0 5.0

      .. tab:: Python

         .. code-block:: python

            ops.section('Elastic', 1, 29000.0, 20.0, 1000.0)
            ops.section('Elastic', 2, 29000.0, 20.0, 1000.0, 300.0, 11200.0, 5.0)

Code Developed by: |fmk|
