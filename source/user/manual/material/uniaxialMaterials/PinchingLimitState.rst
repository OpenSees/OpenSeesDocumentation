.. _PinchingLimitState:

PinchingLimitState Material
***************************

.. tabs::

   .. tab:: Tcl

      .. function:: uniaxialMaterial PinchingLimitStateMaterial $matTag $nodeT $nodeB $driftAxis $Kelas $crvTyp $crvTag $YpinchUPN $YpinchRPN $XpinchRPN $YpinchUNP $YpinchRNP $XpinchRNP $dmgStrsLimE $dmgDispMax $dmgE1 $dmgE2 $dmgE3 $dmgE4 $dmgELim $dmgR1 $dmgR2 $dmgR3 $dmgR4 $dmgRLim $dmgRCyc $dmgS1 $dmgS2 $dmgS3 $dmgS4 $dmgSLim $dmgSCyc

      .. function:: uniaxialMaterial PinchingLimitStateMaterial $matTag $nodeT $nodeB $driftAxis $Kelas $crvTyp $crvTag $eleTag $b $d $h $a $st $As $Acc $ld $db $rhot $fc $fy $fyt

   .. tab:: Python

      .. code-block:: python

         ops.uniaxialMaterial('PinchingLimitStateMaterial', matTag, nodeT, nodeB, driftAxis, Kelas, crvTyp, crvTag, YpinchUPN, YpinchRPN, XpinchRPN, YpinchUNP, YpinchRNP, XpinchRNP, dmgStrsLimE, dmgDispMax, dmgE1, dmgE2, dmgE3, dmgE4, dmgELim, dmgR1, dmgR2, dmgR3, dmgR4, dmgRLim, dmgRCyc, dmgS1, dmgS2, dmgS3, dmgS4, dmgSLim, dmgSCyc)
         ops.uniaxialMaterial('PinchingLimitStateMaterial', matTag, nodeT, nodeB, driftAxis, Kelas, crvTyp, crvTag, eleTag, b, d, h, a, st, As, Acc, ld, db, rhot, fc, fy, fyt)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $matTag, |integer|, unique uniaxial material tag
   $nodeT, |integer|, "tag of the node at the first end of the associated frame member"
   $nodeB, |integer|, "tag of the node at the last end of the associated frame member"
   $driftAxis, |integer|, "axis of the drift along which the lateral strength degrades: 1 x, 2 y, 3 z; orthogonal to the axis of the measured rotation of the limit curve"
   $Kelas, |float|, "initial elastic stiffness, > 0. In mode 2 it can also be -1 to -4 (see note 2)"
   $crvTyp, |integer|, "type of limit curve: 0 none, 1 axial, 2 RotationShearCurve"
   $crvTag, |integer|, tag of the limit curve
   $YpinchUPN $YpinchRPN $XpinchRPN, |float|, "mode 1: unloading force, reloading force and reloading displacement pinching factors, for loading in the negative direction (the first between 0 and 1, the others between -1 and 1)"
   $YpinchUNP $YpinchRNP $XpinchRNP, |float|, "mode 1: the same, for loading in the positive direction"
   $dmgStrsLimE, |float|, "mode 1: force limit for elastic stiffness damage, typically the lower of the shear strength and the shear at flexural yield; 1 if not used"
   $dmgDispMax, |float|, "mode 1: ultimate drift at failure, used for strength and stiffness damage; 1 if not used"
   $dmgE1 ... $dmgELim, |float|, "mode 1: elastic stiffness damage factors alpha1 to alpha4, and limit Dlim (0 to 1) of Eq. 1"
   $dmgR1 ... $dmgRLim, |float|, "mode 1: reloading stiffness damage factors, and limit"
   $dmgRCyc, |float|, "mode 1: cyclic reloading stiffness damage index, 0 to 1"
   $dmgS1 ... $dmgSLim, |float|, "mode 1: backbone strength damage factors, and limit"
   $dmgSCyc, |float|, "mode 1: cyclic backbone strength damage index, 0 to 1"
   $eleTag, |integer|, "mode 2: tag of the beam-column element from which the axial load is obtained"
   $b $d $h $a, |float|, "mode 2: column width, depth, height and shear span (in)"
   $st, |float|, "mode 2: spacing of the transverse reinforcement (in)"
   $As $Acc, |float|, "mode 2: total area of the longitudinal bars, and gross confined concrete area (in^2)"
   $ld $db, |float|, "mode 2: development length (ACI 318-11 Eq. 12-1 and 12-2) and diameter of the longitudinal bars (in)"
   $rhot, |float|, "mode 2: transverse reinforcement ratio"
   $fc $fy $fyt, |float|, "mode 2: concrete strength, and longitudinal and transverse steel yield strengths (ksi)"


.. rubric:: Discussion

This command is used to construct a PinchingLimitState material, which simulates a pinched load-deformation response with degradation under cyclic loading, typically for a shear spring in series with a frame member [1]_ [2]_ [3]_. It works with the RotationShearCurve limit surface [4]_, which monitors a deformation and/or force in the associated frame member, and triggers the degrading behaviour when a limiting value is reached.

The material can be used in two modes:

* **Mode 1, direct input:** the pinching and damage parameters are given (32 values).
* **Mode 2, calibrated:** for shear-critical reinforced concrete columns, only the column properties are given, and the model computes the pinching and damage parameters (21 values).

.. figure:: figures/PinchingLimitState/PinchingLimitStateMaterial2.png
   :align: center
   :width: 60%

   Modeling of a column with shear springs in series with (a) distributed plasticity and (b) lumped plasticity elements

.. figure:: figures/PinchingLimitState/PinchingLimitStateMaterial1-2.jpg
   :align: center
   :width: 60%

   Response of the material: initiation of lateral-strength degradation, pinching and damage

The material, with the limit surface: continuously monitors the forces and deformations in the frame members for the conditions that trigger lateral-strength degradation; compensates for the flexural deformation offsets that arise from the degrading behaviour of the shear springs; and triggers the degradation by a limiting lateral force or element deformation, whichever is reached first. During degradation, the reloading stiffness and backbone are adjusted automatically to give a symmetric lateral load vs displacement response.

Damage based on the number of cycles is introduced with **$dmgRCyc** and **$dmgSCyc**. The elastic stiffness, reloading stiffness and strength are degraded with the energy and displacement damage model of Mitra and Lowes [5]_:

.. math::

   D_{soft} = \alpha_1 \left( \frac{\delta_{max}}{\delta_{Esf}} \right)^{\alpha_3} + \alpha_2 \left( \frac{E_i}{E_{mono}} \right)^{\alpha_4} \le D_{lim}, \qquad E_i = \int_0^{\delta_{max}} V \, d\delta, \qquad D_{soft} \le 1

.. note::

   #. The nodes, and in mode 2 the element, must exist when the material is defined.
   #. In mode 2, **$Kelas** can be: -4, double curvature with shear springs at both column ends; -3, double curvature with a spring at one end; -2, single curvature with springs at both ends; -1, single curvature with a spring at one end; or a positive value, the shear stiffness. For columns in frames, double curvature usually best represents the end conditions.
   #. In Tcl the material can also be called **PinchingLimitState**; Python accepts only **PinchingLimitStateMaterial**.
   #. The limit curve is defined with the **limitCurve** command, which is not yet documented in this manual.

.. admonition:: Example:

   The following example defines a material in direct input mode, between nodes **3** and **4**, with no limit curve and no damage.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            uniaxialMaterial PinchingLimitStateMaterial 1 3 4 1 1000.0 0 0 0.5 0.5 0.5 0.5 0.5 0.5 1.0 1.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0

      .. tab:: Python

         .. code-block:: python

            ops.uniaxialMaterial('PinchingLimitStateMaterial', 1, 3, 4, 1, 1000.0, 0, 0, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 1.0, 1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0)

.. [1] LeBorgne, M.R. "Modeling the Post Shear Failure Behavior of Reinforced Concrete Columns", PhD Dissertation, University of Texas at Austin, 2012.
.. [2] LeBorgne, M.R. and Ghannoum, W.M. "Analytical Element for Simulating Lateral-Strength Degradation in Reinforced Concrete Columns and Other Frame Members", Journal of Structural Engineering, ASCE, 140(7), 04014038, 2014.
.. [3] LeBorgne, M.R. and Ghannoum, W.M. "Calibrated Analytical Element for Lateral-Strength Degradation of Reinforced Concrete Columns", Engineering Structures, 81, 35-48, 2014.
.. [4] Ghannoum, W.M. and Moehle, J.P. "Rotation-Based Shear Failure Model for Lightly Confined Reinforced Concrete Columns", Journal of Structural Engineering, ASCE, 138(10), 1267-1278, 2012.
.. [5] Mitra, N. and Lowes, L.N. "Evaluation, Calibration, and Verification of a Reinforced Concrete Beam-Column Joint Model", Journal of Structural Engineering, ASCE, 133(1), 105-120, 2007.

Code Developed by: Matthew LeBorgne and Wassim M. Ghannoum, University of Texas at Austin
