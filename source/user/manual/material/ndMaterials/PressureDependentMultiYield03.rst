.. _PressureDependentMultiYield03:

PressureDependMultiYield03 Material
***********************************

.. tabs::

   .. tab:: Tcl

      .. function:: nDMaterial PressureDependMultiYield03 $tag $nd $rho $refShearModul $refBulkModul $frictionAng $peakShearStra $refPress $pressDependCoe $PTAng $mType $ca $cb $cc $cd $ce $da $db $dc <$noYieldSurf <$r1 $Gs1 ...> $liquefac1 $liquefac2 $pa $s0>

   .. tab:: Python

      .. code-block:: python

         ops.nDMaterial('PressureDependMultiYield03', tag, nd, rho, refShearModul, refBulkModul, frictionAng, peakShearStra, refPress, pressDependCoe, PTAng, mType, ca, cb, cc, cd, ce, da, db, dc, <noYieldSurf, <*yieldSurf>, liquefac1, liquefac2, pa, s0>)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $tag, |integer|, unique nD material tag
   $nd ... $PTAng, |float|, "as for :ref:`PressureDependMultiYield02 <PressureDependentMultiYield02>`"
   $mType, |integer|, "the relation between the friction angle and the yield surface: 0 triaxial compression, 1 triaxial extension, 2 direct shear"
   $ca $cb $cc $cd $ce, |float|, "contraction parameters, defining the rate of contraction (pore pressure buildup); see Tables 1 and 2"
   $da $db $dc, |float|, "dilation parameters, defining the rate of dilation; see Tables 1 and 2"
   $noYieldSurf <$r1 $Gs1 ...>, |integer|, "number of yield surfaces, and optional user-defined backbone, as for PressureDependMultiYield02 (optional: default = 20)"
   $liquefac1 $liquefac2, |float|, "damage parameters of the accumulation of permanent shear strain (optional: default = 1.0 and 0.0)"
   $pa, |float|, "atmospheric pressure (optional: default = 101 kPa)"
   $s0, |float|, "numerical constant, the octahedral shear strength at zero mean effective pressure (optional: default = 1.73 kPa); see Table 2"


.. rubric:: Discussion

This command is used to construct a PressureDependMultiYield03 material, a modification of :ref:`PressureDependMultiYield02 <PressureDependentMultiYield02>` [1]_ that follows the established guidelines on the dependence of liquefaction triggering on the number of loading cycles, the effective overburden stress (:math:`K_\sigma`), and the static shear stress (:math:`K_\alpha`). The contraction and dilation parameters replace those of PressureDependMultiYield02. Element drivers for single element simulations under undrained cyclic, undrained monotonic, drained cyclic and drained monotonic loading can be downloaded from the `OpenSees wiki <https://opensees.berkeley.edu/wiki/index.php/PDMY03_elementdriver>`__.

Table 1 gives the calibrated input parameters proposed for four relative densities, and Table 2 a description of each parameter and of the calibration procedure [1]_.

.. csv-table:: Table 1. Model Input Parameters
   :header: "Model parameter", "Loose Sand", "Medium Dense Sand", "Dense Sand", "Very Dense Sand"
   :widths: 40, 15, 15, 15, 15

   ":math:`(N_1)_{60}` \*", 5, 15, 25, 35
   "Relative density, :math:`D_R` \*", 33%, 57%, 74%, 87%
   "Cyclic resistance ratio, :math:`CRR_{\sigma'_v=1,M=7.5}` \*", 0.09, 0.16, 0.29, N.A.
   "Density, :math:`\rho`", 1.94 tonne/m\ :sup:`3`, 1.99 tonne/m\ :sup:`3`, 2.03 tonne/m\ :sup:`3`, 2.06 tonne/m\ :sup:`3`
   "Reference mean effective pressure, :math:`p'_r`", 101 kPa, 101 kPa, 101 kPa, 101 kPa
   "Small-strain shear modulus at reference pressure, :math:`G_{max,r}`", 46.9 MPa, 73.7 MPa, 94.6 MPa, 111.9 MPa
   "Maximum shear strain at reference pressure, :math:`\gamma_{max,r}`", 0.1, 0.1, 0.1, 0.1
   "Bulk modulus at reference pressure, :math:`B_r`", 125.1 MPa, 196.8 MPa, 252.6 MPa, 298.3 MPa
   "Pressure dependence coefficient, :math:`d`", 0.5, 0.5, 0.5, 0.5
   "DSS friction angle, :math:`\varphi_{DSS}` \*", 30°, 35°, 40°, 45°
   "Model friction angle, :math:`\varphi`", 25.4°, 30.3°, 35.8°, 42.2°
   "Phase transformation angle, :math:`\varphi_{PT}`", 20.4°, 25.3°, 30.8°, 37.2°
   "Contraction coefficient, :math:`c_a`", 0.03, 0.012, 0.005, 0.001
   "Contraction coefficient, :math:`c_b`", 5.0, 3.0, 1.0, 0.0
   "Contraction coefficient, :math:`c_c`", 0.2, 0.4, 0.6, 0.8
   "Contraction coefficient, :math:`c_d`", 16.0, 9.0, 4.6, 2.2
   "Contraction coefficient, :math:`c_e`", 2.0, 0.0, -1.0, 0.0
   "Dilation coefficient, :math:`d_a`", 0.15, 0.3, 0.45, 0.6
   "Dilation coefficient, :math:`d_b`", 3.0, 3.0, 3.0, 3.0
   "Dilation coefficient, :math:`d_c`", -0.2, -0.3, -0.4, -0.5
   ":math:`S_0`", 1.73 kPa, 1.73 kPa, 1.73 kPa, 1.73 kPa

\* These are not input parameters of the constitutive model, but parameters computed during the model calibration.

.. csv-table:: Table 2. Description of Calibration Parameters
   :header: "Parameter", "Description"
   :widths: 15, 70

   ":math:`(N_1)_{60}`", "Corrected SPT blow counts normalized for an overburden stress of 1 atm."
   ":math:`D_R`", "Relative density correlated to the SPT blow count using :math:`D_R = \sqrt{(N_1)_{60}/46}` from Idriss and Boulanger (2008)."
   ":math:`CRR_{\sigma'_v=1,M=7.5}`", "The cyclic stress ratio to trigger liquefaction under a vertical effective stress of 1 atm in 15 uniform loading cycles (the equivalent number of uniform cycles for a magnitude 7.5 earthquake, based on Seed and Idriss, 1982). Triggering of liquefaction is defined here as the moment at which the material reaches a single-amplitude shear strain of 3%. The liquefaction triggering correlations by Idriss and Boulanger (2008) were used in this calibration study: :math:`CRR_{\sigma'_v=1,M=7.5} = \exp\left( \frac{(N_1)_{60}}{14.1} + \left(\frac{(N_1)_{60}}{126}\right)^2 - \left(\frac{(N_1)_{60}}{23.6}\right)^3 + \left(\frac{(N_1)_{60}}{25.4}\right)^4 - 2.8 \right)`"
   ":math:`p'_r`", "Reference mean effective pressure at which the small-strain shear modulus (:math:`G_{max,r}`) and bulk modulus (:math:`B_r`) are specified. It is taken as 101 kPa (1 atm) in this calibration."
   ":math:`G_{max,r}`", "Small-strain shear modulus at the reference mean effective pressure (:math:`p'_r`) of 1 atm. :math:`G_{max,r}` was calculated from the shear wave velocity estimates by Andrus and Stokoe (2000), with slight modifications for very small blow counts by Ziotopoulou and Boulanger (2013): :math:`V_{s,\sigma'_v=1} = 85 [(N_1)_{60} + 2.5]^{0.25}`, where :math:`V_{s,\sigma'_v=1}` is the shear wave velocity at a vertical effective stress of 1 atm. :math:`G_{max,r}` was adjusted by a factor of :math:`\sqrt{3/2}` to account for the change in confining pressure from :math:`K_0 = 0.5` to 1.0, using :math:`d = 0.5`."
   ":math:`\gamma_{max,r}`", "The octahedral shear strain at failure at the reference mean effective pressure :math:`p'_r`. This parameter is set to 0.1 (10%) in this calibration."
   ":math:`B_r`", "The bulk modulus at the reference pressure (:math:`p'_r`) is derived from the small-strain shear modulus: :math:`B_r = (B/G) \, G_{max,r}`. The bulk modulus to shear modulus ratio is derived from :math:`B/G = \frac{2(1+\nu)}{3(1-2\nu)} = 2.6`, using a Poisson's ratio of :math:`\nu = 0.33`."
   ":math:`d`", "The pressure dependency coefficient defines the dependency of the small-strain shear modulus and the shape of the modulus reduction curves on the effective confining stress."
   ":math:`\varphi_{DSS}`", "Friction angle obtained from the direct simple shear (DSS) test."
   ":math:`\varphi`", "The input friction angle, which defines the size of the outermost yield surface. To achieve a desired shear strength obtained from DSS tests, the input friction angle can be calculated with: :math:`\varphi = \sin^{-1}\left[\frac{3\tan(\varphi_{DSS})}{2\sqrt{3} + \tan(\varphi_{DSS})}\right]`"
   ":math:`\varphi_{PT}`", "The phase transformation angle, the angle at which the soil behavior changes from contractive to dilative (usually a few degrees smaller than the soil friction angle)."
   ":math:`c_a`", "The main input parameter controlling the contraction rate and, subsequently, the pore water pressure generation rate. This parameter was calibrated to trigger liquefaction in 15 loading cycles at a cyclic stress ratio equal to :math:`CRR_{\sigma'_v=1,M=7.5}`."
   ":math:`c_b`", "This parameter accounts for fabric damage. In the absence of reliable laboratory data that quantify fabric damage, this parameter was calibrated in combination with the other contraction parameters to capture the triggering of liquefaction."
   ":math:`c_c`", "This parameter accounts for the overburden stress effect (i.e. the :math:`K_\sigma` effect)."
   ":math:`c_d`", "A new parameter introduced in the updated model to increase (decrease) the rate of contraction for large (small) shear stress ratios. This feature can be disabled by setting :math:`c_d = 0`."
   ":math:`c_e`", "A new parameter introduced in the updated model to control the dependency of the contraction rate on the static shear stress ratio and achieve the desired :math:`K_\alpha`. This feature can be disabled by setting :math:`c_e = 0`."
   ":math:`d_a`", "This parameter, combined with the difference between :math:`\varphi` and :math:`\varphi_{PT}`, is the primary parameter controlling the dilation tendency after crossing the PT surface. :math:`d_a` was calibrated to produce the desired post-liquefaction shear strain per cycle. This parameter was calibrated simultaneously with the calibration of the model to liquefy at 15 cycles, with the goal of producing approximately 1.5%, 1.0% and 0.5% post-liquefaction shear strain per cycle for :math:`(N_1)_{60}` values of 5, 15 and 25, respectively."
   ":math:`d_b`", "This parameter accounts for fabric damage in the dilation equation. In the absence of reliable laboratory data that quantify fabric damage, this parameter was calibrated in combination with the other dilation parameters to give the desired post-liquefaction accumulation of shear strain."
   ":math:`d_c`", "This parameter accounts for the effect of the overburden stress on the dilation rate (i.e. the :math:`K_\sigma` effect)."
   "NYS", "Number of yield surfaces."
   ":math:`S_0`", "Shear strength at zero mean effective pressure. For sands, a post-liquefaction strength of 2 kPa was assumed, which results in an octahedral shear strength equal to 1.73 kPa, based on :math:`\tau_{12,p'=0} = \frac{2\sqrt{2}}{3} S_0`."

.. note::

   #. The material has an elastic stage, for the application of gravity, and a plastic stage, set with the **updateMaterialStage** command.

.. admonition:: Example:

   The following example defines a medium dense sand, :math:`(N_1)_{60} = 15`, in 2D, with the calibrated parameters of Table 1, in kN, m and tonne units.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            nDMaterial PressureDependMultiYield03 1 2 1.99 73.7e3 196.8e3 30.3 0.1 101.0 0.5 25.3 0 0.012 3.0 0.4 9.0 0.0 0.3 3.0 -0.3

      .. tab:: Python

         .. code-block:: python

            ops.nDMaterial('PressureDependMultiYield03', 1, 2, 1.99, 73.7e3, 196.8e3, 30.3, 0.1, 101.0, 0.5, 25.3, 0, 0.012, 3.0, 0.4, 9.0, 0.0, 0.3, 3.0, -0.3)

.. [1] Khosravifar, A., Elgamal, A., Lu, J. and Li, J. "A 3D Model for Earthquake-Induced Liquefaction Triggering and Post-Liquefaction Response", Soil Dynamics and Earthquake Engineering, 110, 43-52, 2018.

Code Developed by: Zhaohui Yang and Ahmed Elgamal, UC San Diego
