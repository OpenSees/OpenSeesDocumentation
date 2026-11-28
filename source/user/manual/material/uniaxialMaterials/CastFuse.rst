.. _CastFuse:

CastFuse Material
*****************

.. tabs::

   .. tab:: Tcl

      .. function:: uniaxialMaterial CastFuse $matTag $n $bo $h $fy $E $L $b $R0 $cR1 $cR2 $a1 $a2 $a3 $a4

   .. tab:: Python

      .. code-block:: python

         ops.uniaxialMaterial('CastFuse', matTag, n, bo, h, fy, E, L, b, R0, cR1, cR2, a1, a2, a3, a4)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $matTag, |integer|, unique uniaxial material tag
   $n, |float|, number of yielding fingers of the brace
   $bo, |float|, width of a yielding finger at its base
   $h, |float|, thickness of a yielding finger
   $fy, |float|, yield strength of the steel of the fingers
   $E, |float|, elastic modulus of the steel of the fingers
   $L, |float|, height of a yielding finger
   $b, |float|, strain hardening ratio
   $R0 $cR1 $cR2, |float|, "parameters controlling the Bauschinger effect; recommended: R0 = 10 to 30, cR1 = 0.925, cR2 = 0.15"
   $a1 $a2, |float|, "isotropic hardening in compression: increase of the compression yield envelope, as a fraction of the yield strength, after a plastic deformation of $a2 Pp/Kp"
   $a3 $a4, |float|, "isotropic hardening in tension: increase of the tension yield envelope, as a fraction of the yield strength, after a plastic deformation of $a4 Pp/Kp"


.. rubric:: Discussion

This command is used to construct a CastFuse material, which simulates the hysteretic response of a cast steel yielding fuse (CSF) for concentrically braced frames [1]_ [2]_. Isotropic hardening is modeled with the rules of Filippou et al. [3]_.

After yielding, the monotonic backbone of a CSF brace with known properties has the closed-form solution

.. math::

   P = \frac{P_p}{\cos(2 \delta / L)}, \qquad P_p = \frac{n b_o h^2 f_y}{4 L}, \qquad K_p = \frac{n b_o E h^3}{6 L^3}

where :math:`\delta` is the axial deformation of the brace, :math:`P_p` its yield strength and :math:`K_p` its elastic stiffness.

.. figure:: figures/CastFuse/ExperimentalData-CastFuse.png
   :align: center
   :width: 60%

   Simulated and experimental response of a CSF brace with n = 10, bo = 250 mm, h = 34 mm, fy = 0.365 kN/mm2, E = 200 kN/mm2 and L = 250 mm (experimental data from Gray et al.)


.. note::

   #. The four isotropic hardening parameters are required.
   #. **Cast** is another name for this material.

.. admonition:: Example:

   The following example defines the CSF brace tested at the University of Toronto by Gray et al., in kN and mm units: 10 yielding fingers, a base width of 250 mm, a thickness of 34 mm and a height of 250 mm.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            uniaxialMaterial CastFuse 1 10 250.0 34.0 0.365 200.0 250.0 0.0 19.0 0.925 0.15 0.02 0.70 0.02 0.70

      .. tab:: Python

         .. code-block:: python

            ops.uniaxialMaterial('CastFuse', 1, 10, 250.0, 34.0, 0.365, 200.0, 250.0, 0.0, 19.0, 0.925, 0.15, 0.02, 0.70, 0.02, 0.70)

.. [1] Gray, M.G., Christopoulos, C. and Packer, J.A. "Cast Steel Yielding Fuse for Concentrically Braced Frames", Proceedings of the 9th U.S. National and 10th Canadian Conference on Earthquake Engineering, Toronto, Paper No. 595, 2010.
.. [2] Gray, M.G., Christopoulos, C., Packer, J.A. and Lignos, D.G. "Development, Validation and Modeling of the New Cast Steel Yielding Brace System", Proceedings of the ASCE Structures Congress, Chicago, 2012.
.. [3] Filippou, F.C., Popov, E.P. and Bertero, V.V. "Effects of Bond Deterioration on Hysteretic Behavior of Reinforced Concrete Joints", Report EERC 83-19, University of California, Berkeley, 1983.

Code Developed by: Dimitrios G. Lignos, McGill University
