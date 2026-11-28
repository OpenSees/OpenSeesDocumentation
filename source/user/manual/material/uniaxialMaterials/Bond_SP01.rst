.. _Bond_SP01:

Bond_SP01 Material
******************

.. tabs::

   .. tab:: Tcl

      .. function:: uniaxialMaterial Bond_SP01 $matTag $Fy $Sy $Fu $Su $b $R <$Cd $db $fc $la>

   .. tab:: Python

      .. code-block:: python

         ops.uniaxialMaterial('Bond_SP01', matTag, Fy, Sy, Fu, Su, b, R, Cd, db, fc, la)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $matTag, |integer|, unique uniaxial material tag
   $Fy, |float|, yield strength of the reinforcing steel
   $Sy, |float|, "slip of the bar at the member interface at yield (see note 2)"
   $Fu, |float|, ultimate strength of the reinforcing steel
   $Su, |float|, "slip of the bar at the loaded end at bar fracture, typically 30 to 40 $Sy"
   $b, |float|, "initial hardening ratio of the monotonic slip vs bar stress response, 0.3 to 0.5"
   $R, |float|, "pinching factor of the cyclic slip vs bar stress response, 0.5 to 1.0"
   $Cd $db $fc $la, |float|, "bond damage factor, bar diameter, concrete strength and anchorage length (optional: see note 3)"


.. rubric:: Discussion

This command is used to construct a Bond_SP01 material, a model of the bar stress vs slip response of fully anchored reinforcing bars, due to strain penetration along part of their anchorage length, e.g. column and wall bars anchored in footings or bridge joints [1]_. With suitable parameters, it can also be used at beam ends.

The deformation of a member end includes flexural deformation and a rotation at the end due to the slip of the bars from the adjoining footing or joint. Ignoring this end rotation overestimates the strains and curvatures in the critical region. To model it, a zero-length section element is placed at the intersection of the member and the footing or joint: a duplicate node is added, and its translational degrees-of-freedom are constrained to the original node, as the zero-length section element has no shear resistance. As the element has unit length, its elongation and rotation equal the axial strain and curvature of the section. The steel fibers of the section use the Bond_SP01 material, with the bar slip in place of the strain. The concrete fibers can use a standard concrete material, e.g. Concrete02, made perfectly plastic once the stress drops to 80% of the confined compressive strength.

.. figure:: figures/Bond_SP01/BondSPMonotonic.png
   :align: center
   :width: 60%

   Monotonic bar stress vs slip response

.. figure:: figures/Bond_SP01/BondSPCyclic.png
   :align: center
   :width: 60%

   Cyclic bar stress vs slip response

.. figure:: figures/Bond_SP01/BondSPPinching.png
   :align: center
   :width: 60%

   Pinching effect represented by $R

.. note::

   #. The material relates bar stress and slip, so its deformation is the slip of the bar.
   #. The slip at yield can be estimated, in inches, with :math:`d_b` in inches and :math:`f_y` and :math:`f'_c` in psi, as

      .. math::

         s_y = 0.1 \left( \frac{d_b}{4000} \frac{f_y}{\sqrt{f'_c}} (2 \alpha + 1) \right)^{1/\alpha} + 0.013

      where :math:`\alpha` is the parameter of the local bond-slip relation, 0.4 in the CEB-FIP Model Code 90.
   #. The four optional arguments are accepted, but are not used by the current implementation.

.. admonition:: Example:

   The following example defines a Bond_SP01 material, in ksi and inch units, for a bar with a yield strength of **60.0**, a slip at yield of **0.02**, an ultimate strength of **90.0** and a slip at fracture of **0.7**.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            uniaxialMaterial Bond_SP01 1 60.0 0.02 90.0 0.7 0.4 0.8

      .. tab:: Python

         .. code-block:: python

            ops.uniaxialMaterial('Bond_SP01', 1, 60.0, 0.02, 90.0, 0.7, 0.4, 0.8)

.. [1] Zhao, J. and Sritharan, S. "Modeling of Strain Penetration Effects in Fiber-Based Analysis of Reinforced Concrete Structures", ACI Structural Journal, 104(2), 133-141, 2007.

Code Developed by: Jian Zhao, University of Wisconsin, Milwaukee, and Sri Sritharan, Iowa State University
