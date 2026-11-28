.. _UVCUniaxial:

UVCuniaxial Material
********************

.. tabs::

   .. tab:: Tcl

      .. function:: uniaxialMaterial UVCuniaxial $matTag $E $fy $QInf $b $DInf $a $N $C1 $gamma1 <$C2 $gamma2 ... $C8 $gamma8>

   .. tab:: Python

      .. code-block:: python

         ops.uniaxialMaterial('UVCuniaxial', matTag, E, fy, QInf, b, DInf, a, N, C1, gamma1, ...)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $matTag, |integer|, unique uniaxial material tag
   $E, |float|, elastic modulus
   $fy, |float|, initial yield stress
   $QInf, |float|, maximum increase of the yield stress due to cyclic (isotropic) hardening
   $b, |float|, "saturation rate of $QInf, b > 0"
   $DInf, |float|, "decrease of the initial yield stress, due to discontinuous yielding; 0.0 to neglect the update of the model"
   $a, |float|, "saturation rate of $DInf, a > 0 (any positive value if $DInf = 0)"
   $N, |integer|, "number of backstresses, 1 to 8"
   $C1 $gamma1 ..., |float|, "kinematic hardening parameter and its saturation rate, for each of the N backstresses"


.. rubric:: Discussion

This command is used to construct an Updated Voce-Chaboche (UVC) material [1]_, which combines the Voce isotropic hardening law with the Chaboche nonlinear kinematic hardening law, with up to 8 backstresses. The model is updated to represent the permanent decrease of the yield stress that is observed in mild steels with discontinuous yielding (a yield plateau), controlled by :math:`D_\infty` and :math:`a`.

Multiaxial and plane stress versions of the material, with the same hardening rules, are available as nD materials.

The parameters for structural steels were calibrated with true stress and strain, :math:`\varepsilon_{true} = \ln(1 + \Delta L / L_0)` and :math:`\sigma_{true} = (F/A_0)(1 + \Delta L / L_0)`, by minimizing the squared strain energy error over at least five coupon tests, and enforcing non-softening behaviour. The calibration tool, RESSPyLab, is available on PyPI.

.. csv-table:: Calibrated UVC parameters for structural steels [1]_ (E in GPa; fy, QInf, DInf and C in MPa)
   :header: "Steel", "E", "fy", "QInf", "b", "DInf", "a", "C1", "gamma1", "C2", "gamma2"
   :widths: 22, 7, 7, 7, 6, 7, 7, 9, 7, 8, 7

   S355J2+N (25 mm plate), 197.41, 338.80, 134.34, 14.71, 133.75, 229.25, 26242.00, 199.04, 2445.30, 11.66
   S355J2+N (50 mm plate), 185.97, 332.18, 120.48, 8.14, 93.15, 261.75, 21102.00, 173.60, 2300.60, 10.42
   S355J2+N (HEB500 flange), 192.13, 315.04, 138.01, 11.36, 96.16, 223.66, 18587.84, 257.31, 1351.98, 6.52
   S355J2+N (HEB500 web), 199.68, 334.94, 139.32, 14.07, 120.33, 274.73, 28528.03, 315.17, 2569.45, 24.68
   S460NL (25 mm plate), 187.61, 439.20, 97.35, 14.02, 136.64, 226.40, 26691.00, 188.75, 2892.40, 10.44
   S690QL (25 mm plate), 188.63, 685.39, 0.11, 0.11, 132.30, 285.15, 34575.00, 185.16, 3154.20, 20.14
   A992 Gr. 50 (W14X82 web), 210.74, 378.83, 122.63, 19.74, 143.49, 248.14, 31638.00, 277.32, 1548.60, 9.04
   A992 Gr. 50 (W14X82 flange), 191.02, 373.72, 141.47, 15.20, 135.95, 211.16, 25621.00, 235.12, 942.18, 3.16
   A500 Gr. B (HSS305X16), 191.21, 324.09, 228.02, 0.11, 50.41, 270.40, 17707.00, 207.18, 1526.20, 6.22
   BCP325 (22 mm plate), 178.61, 368.03, 112.25, 10.78, 105.95, 221.92, 20104.00, 200.43, 2203.00, 11.76
   BCR295 (HSS350X22), 178.74, 412.21, 0.09, 0.09, 103.30, 212.83, 20750.59, 225.26, 1245.04, 2.09
   HYP400 (27 mm plate), 189.36, 454.46, 62.63, 16.57, 109.28, 145.74, 13860.00, 141.61, 1031.10, 3.53


.. figure:: figures/UVCuniaxial/UVC_Opensees_valid_s22.png
   :align: center
   :width: 60%

   Validation of the UVC model against the built-in nonlinear isotropic/kinematic hardening material in Abaqus

.. figure:: figures/UVCuniaxial/A992_flange_UVC.png
   :align: center
   :width: 60%

   UVC model compared with uniaxial coupon tests, A992 Gr. 50 W14X82 flange

.. figure:: figures/UVCuniaxial/S355j2_UVC.png
   :align: center
   :width: 60%

   UVC model compared with uniaxial coupon tests, S355J2+N 25 mm plate

.. note::

   #. Only the first **$N** pairs of **$C** and **$gamma** are read.
   #. Reference [1]_ is the one to cite for the model; the report [2]_ gives further details.

.. admonition:: Example:

   The following example defines a UVC material for an A992 Gr. 50 W14X82 flange, from the table above, with two backstresses, in MPa units, then one with the updated part neglected (:math:`D_\infty = 0`).

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            uniaxialMaterial UVCuniaxial 1 191020.0 373.72 141.47 15.20 135.95 211.16 2 25621.0 235.12 942.18 3.16
            uniaxialMaterial UVCuniaxial 2 179800.0 318.5 100.7 8.0 0.0 1.0 2 11608.2 145.2 1026.3 4.7

      .. tab:: Python

         .. code-block:: python

            ops.uniaxialMaterial('UVCuniaxial', 1, 191020.0, 373.72, 141.47, 15.20, 135.95, 211.16, 2, 25621.0, 235.12, 942.18, 3.16)
            ops.uniaxialMaterial('UVCuniaxial', 2, 179800.0, 318.5, 100.7, 8.0, 0.0, 1.0, 2, 11608.2, 145.2, 1026.3, 4.7)

.. [1] Hartloper, A.R., de Castro e Sousa, A. and Lignos, D.G. "Constitutive Modeling of Structural Steels: Nonlinear Isotropic/Kinematic Hardening Material Model and its Calibration", Journal of Structural Engineering, ASCE, doi:10.1061/(ASCE)ST.1943-541X.0002964.
.. [2] Hartloper, A.R., de Castro e Sousa, A. and Lignos, D.G. "A Nonlinear Isotropic/Kinematic Hardening Model for Materials with Discontinuous Yielding", Report No. 271062, RESSLab, EPFL, 2019.

Code Developed by: Alex Hartloper, EPFL
