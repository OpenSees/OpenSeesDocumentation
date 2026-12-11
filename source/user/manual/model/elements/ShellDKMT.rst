.. _ShellDKMT:

ShellDKMT Element
^^^^^^^^^^^^^^^^^

This command constructs a three-node flat triangular shell element. The plate bending part is the Discrete Kirchhoff-Mindlin Triangle (DKMT) of Katili (1993), which includes transverse shear deformation; the membrane part is the constant strain triangle (CST) with a penalty-tied drilling DOF. Use with ``-ndm 3 -ndf 6``.

Unlike :ref:`ShellDKGT` (DKT, Kirchhoff only), the element is valid for both thin and moderately thick shells, and it reduces to DKT as the shear stiffness becomes large (no shear locking).

.. tabs::

   .. tab:: Tcl

      .. function:: element ShellDKMT $eleTag $iNode $jNode $kNode $secTag <-drill $alpha>

   .. tab:: Python

      .. code-block:: python

         ops.element('ShellDKMT', eleTag, iNode, jNode, kNode, secTag, <'-drill', alpha>)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $eleTag, |integer|, unique element tag
   $iNode $jNode $kNode, |integer|, three nodes in clockwise or counter-clockwise order
   $secTag, |integer|, tag of a previously defined section object with 8 generalized strains
   $alpha, |float|, penalty factor of the drilling DOF (optional; default 1.0e-4)

.. note::

   1. The section may be an :ref:`ElasticMembranePlateSection`, a :ref:`PlateFiberSection`, or a layered shell section. One section is used at each of the three mid-side integration points.

   2. The drilling DOF :math:`\theta_{z,i}` is tied to the in-plane rigid rotation of the CST, :math:`(v_{,x} - u_{,y})/2`, with the penalty stiffness :math:`k = \alpha \, D_{22} \, A / 3`, where :math:`D_{22}` is the membrane shear stiffness of the section and :math:`A` the element area. Rigid body rotations are stress free.

   3. The shear energy is constant over the element (assumed shear strain field). The coupling matrices of the DKMT are formed with the initial section stiffness.

   4. This is a linear small-deformation formulation. ``-damp``, geometric nonlinearity, and a quadrilateral counterpart (DKMQ) are not implemented.

   5. The mass matrix is the consistent translational mass. Self weight can be applied with ``eleLoad -ele $eleTag -type -selfWeight $xf $yf $zf``.

   6. Valid :ref:`elementRecorder` queries include ``forces``, ``globalForces``, ``stresses``, ``strains``, and ``material $matNum ...`` (or ``section $secNum ...``).

.. admonition:: Example

   1. **Tcl Code**

   .. code-block:: tcl

      section ElasticMembranePlateSection 1 2.5e7 0.2 0.3 2.4
      element ShellDKMT 1 1 2 3 1
      element ShellDKMT 2 1 3 4 1 -drill 1.0e-4

   2. **Python Code**

   .. code-block:: python

      ops.section('ElasticMembranePlateSection', 1, 2.5e7, 0.2, 0.3, 2.4)
      ops.element('ShellDKMT', 1, 1, 2, 3, 1)
      ops.element('ShellDKMT', 2, 1, 3, 4, 1, '-drill', 1.0e-4)

.. admonition:: Reference

   I. Katili, "A new discrete Kirchhoff-Mindlin element based on Mindlin-Reissner plate theory and assumed shear strain fields - Part I: An extended DKT element for thick-plate bending analysis", International Journal for Numerical Methods in Engineering, 36 (1993) 1859-1883.

Code developed by: Nobuyuki Takimoto
