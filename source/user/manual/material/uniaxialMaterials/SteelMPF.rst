.. _SteelMPF:

SteelMPF Material
*****************

.. tabs::

   .. tab:: Tcl

      .. function:: uniaxialMaterial SteelMPF $matTag $fyp $fyn $E0 $bp $bn $R0 $cR1 $cR2 <$a1 $a2 $a3 $a4>

   .. tab:: Python

      .. code-block:: python

         ops.uniaxialMaterial('SteelMPF', matTag, fyp, fyn, E0, bp, bn, R0, cR1, cR2, a1, a2, a3, a4)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $matTag, |integer|, unique uniaxial material tag
   $fyp, |float|, yield strength in tension
   $fyn, |float|, "yield strength in compression (positive)"
   $E0, |float|, initial tangent modulus
   $bp, |float|, strain hardening ratio in tension
   $bn, |float|, strain hardening ratio in compression
   $R0, |float|, "initial value of the curvature parameter R (recommended: 20)"
   $cR1, |float|, "curvature degradation parameter (recommended: 0.925)"
   $cR2, |float|, "curvature degradation parameter (recommended: 0.15 or 0.0015)"
   $a1, |float|, "isotropic hardening in compression: increase of the compression yield envelope, as a fraction of the compressive yield strength, after a plastic tensile strain of $a2 fyp/E0 (optional: default = 0.0; recommended: 0.01)"
   $a2, |float|, "see $a1 (optional: default = 1.0; recommended: 7.0)"
   $a3, |float|, "isotropic hardening in tension: increase of the tension yield envelope, as a fraction of the tensile yield strength, after a plastic compressive strain of $a4 fyn/E0 (optional: default = 0.0; recommended: 0.01)"
   $a4, |float|, "see $a3 (optional: default = 1.0; recommended: 7.0)"


.. rubric:: Discussion

This command is used to construct a SteelMPF material, the uniaxial steel model of Menegotto and Pinto [1]_, extended by Filippou et al. [2]_ to include isotropic strain hardening, as implemented by Kolozvari et al. [3]_. The stress-strain curve is a curved transition between two asymptotes, of slopes :math:`E_0` and :math:`b E_0`, whose curvature, and so the Bauschinger effect, is governed by a parameter :math:`R` that depends on the strain difference from the previous reversal point.

Compared with :ref:`Steel02 <steel02>`, which implements the same model, SteelMPF:

* allows different yield strengths and hardening ratios in tension and compression;
* degrades the curvature parameter :math:`R` in both the pre-yield and post-yield regions, while Steel02 degrades it only after yield;
* does not overshoot the stress on reloading after partial unloading, which in Steel02 gives a non-physical hardening.

.. figure:: figures/SteelMPF/SteelMPF.png
   :align: center
   :width: 60%

   Constitutive model for steel (Menegotto and Pinto, 1973)

.. figure:: figures/SteelMPF/SteelMPF_1.png
   :align: center
   :width: 60%

   Degradation of the cyclic curvature in the pre-yield region: Steel02 and SteelMPF

.. figure:: figures/SteelMPF/Steel_MPF_02.png
   :align: center
   :width: 60%

   Stress overshooting on reloading after low-amplitude unloading: Steel02 and SteelMPF

.. note::

   #. The four isotropic hardening parameters are optional, but must be given together.

.. admonition:: Example:

   The following example defines a SteelMPF material with a yield strength of **60.0** ksi in tension and compression, then the same with isotropic hardening.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            uniaxialMaterial SteelMPF 1 60.0 60.0 29000.0 0.02 0.02 20.0 0.925 0.15
            uniaxialMaterial SteelMPF 2 60.0 60.0 29000.0 0.02 0.02 20.0 0.925 0.15 0.01 7.0 0.01 7.0

      .. tab:: Python

         .. code-block:: python

            ops.uniaxialMaterial('SteelMPF', 1, 60.0, 60.0, 29000.0, 0.02, 0.02, 20.0, 0.925, 0.15)
            ops.uniaxialMaterial('SteelMPF', 2, 60.0, 60.0, 29000.0, 0.02, 0.02, 20.0, 0.925, 0.15, 0.01, 7.0, 0.01, 7.0)

.. [1] Menegotto, M. and Pinto, P.E. "Method of Analysis of Cyclically Loaded RC Plane Frames Including Changes in Geometry and Non-Elastic Behavior of Elements under Normal Force and Bending", Preliminary Report, IABSE, 13, 1973.
.. [2] Filippou, F.C., Popov, E.P. and Bertero, V.V. "Effects of Bond Deterioration on Hysteretic Behavior of Reinforced Concrete Joints", Report EERC 83-19, University of California, Berkeley, 1983.
.. [3] Kolozvari, K., Orakcal, K. and Wallace, J.W. "Shear-Flexure Interaction Modeling of Reinforced Concrete Structural Walls and Columns under Reversed Cyclic Loading", PEER Report 2015/12, University of California, Berkeley, 2015.

Code Developed by: Kristijan Kolozvari, California State University, Fullerton, Kutay Orakcal, Bogazici University, and John Wallace, University of California, Los Angeles
