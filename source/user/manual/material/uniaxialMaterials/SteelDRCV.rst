.. _steeldrcv:

SteelDRCV Material
^^^^^^^^^^^^^^^^^^

.. function:: uniaxialMaterial SteelDRCV $matTag $E $fy $eu $fu $esh <-Psh $Psh> <-shPoint $esh1 $fsh1> <-omegaFac $omegaFac> <-fractStrain $efract> <-bausch $bauschType> <-stiffOutput $stiffopt> <-viscousDamper $kf $nrate> <-Dfu $Dfu> <-lambda $lambda> <-np $np> <-EuAsy $EuAsy>

This command is used to construct a SteelDRCV uniaxial steel material. SteelDRCV extends SteelDRC with three additional mechanisms:

1. A viscous overstress term that captures the experimentally observed rate-dependent strengthening of reinforcing steel under transient cyclic loading.
2. A quadrant-dependent pinching formulation that phenomenologically reproduces the stiffness degradation associated with bond slip in fiber-section beam-column elements.
3. A calibratable asymptotic unloading stiffness parameter.

.. tabs::

   .. tab:: Tcl

      .. code-block:: tcl

         uniaxialMaterial SteelDRCV $matTag $E $fy $eu $fu $esh <-Psh $Psh> <-shPoint $esh1 $fsh1> <-omegaFac $omegaFac> <-fractStrain $efract> <-bausch $bauschType> <-stiffOutput $stiffopt> <-viscousDamper $kf $nrate> <-Dfu $Dfu> <-lambda $lambda> <-np $np> <-EuAsy $EuAsy>

   .. tab:: Python

      .. code-block:: python

         ops.uniaxialMaterial('SteelDRCV', matTag, E, fy, eu, fu, esh, '-Psh', Psh, '-shPoint', esh1, fsh1, '-omegaFac', omegaFac, '-fractStrain', efract, '-bausch', bauschType, '-stiffOutput', stiffopt, '-viscousDamper', kf, nrate, '-Dfu', Dfu, '-lambda', lam, '-np', np, '-EuAsy', EuAsy)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $matTag, |integer|, integer tag identifying material
   $E, |float|, Young's modulus
   $fy, |float|, yield strength
   $eu, |float|, uniform strain in tension (natural strain at onset of necking)
   $fu, |float|, stress at $eu (ultimate stress)
   $esh, |float|, strain at onset of strain hardening branch in backbone curve in tension
   $Psh, |float|, "exponent of power function for the strain hardening branch in the backbone curve (optional, default = 3.0)"
   $esh1, |float|, "strain within the strain hardening branch, used to define the shape of the strain hardening curve. Select a value around 30% of the distance between $esh and $eu (optional)."
   $fsh1, |float|, "stress at $esh1 (optional)"
   $omegaFac, |float|, "factor to control the shape or area under the Bauschinger curve for major reversals (optional, default = 1.0)"
   $efract, |float|, "post-necking strain at which the stress capacity is zero (optional, default = -1, corresponding to constant stress equal to $fu after $eu)"
   $bauschType, |integer|, "flag to indicate the method to be used to compute the Bauschinger curve (optional, default = 1). 0: iterative Newton-Raphson (Dodd and Restrepo). 1: closed-form cubic Bezier curve. 2: closed-form NURB curves (Kim and Koutromanos)."
   $stiffopt, |integer|, "flag for value of stiffness returned by the material at each time step (optional, default = 0). 0: tangent stiffness. 1: secant stiffness (stress/strain). 2: Young's modulus"
   $kf, |float|, "viscous overstress coefficient in MPa·s^nrate (optional, default = 125.0). Set to 0 for rate-independent behavior"
   $nrate, |float|, "rate exponent for the viscous overstress (optional, default = 0.75)"
   $Dfu, |float|, "stress amplitude of unloading branch following a strain reversal in terms of the yield strength of the material (optional, default = 1.0)"
   $lambda, |float|, "extent of the pinching zone as a multiple of the last yield strain (optional, default = 1.5). Set to 0 to disable pinching"
   $np, |float|, "exponent controlling the severity of the pinching transition (optional, default = 2.0)"
   $EuAsy, |float|, "asymptotic unloading stiffness parameter (optional, default = 0.80, range: 0.60 to 1.0). Setting EuAsy = 0.82 recovers the original SteelDRC unloading modulus formula"

.. note::

   * Choose between the options ``-Psh``and ``-shPoint`` to define the shape of the strain hardening branch in the backbone curve. If both inputs are used, and values for $esh1 and $fsh1 greater than 0 are given, the ``-shPoint`` parameter will control.

   * The viscous overstress is computed as:

     :math:`\sigma_v = k_f \cdot |\dot{\varepsilon}|^{n_{rate}}`

     where math:`\dot{\varepsilon}` is the strain rate, reconstructed internally from the committed strain history and the analysis time step (``ops_Dt``). The overstress is additive: the total stress is the sum of the hysteretic (rate-independent) stress and the viscous overstress. When the strain rate is zero, the overstress drops to zero.

   * The material implements ``getDampTangent()``, which returns:

     :math:`C_d = k_f \cdot n_{rate} \cdot |\dot{\varepsilon}|^{(n_{rate}-1)} / dt`

     This is used by the OpenSees solver to assemble the velocity-dependent damping matrix for implicit dynamic analysis.

   * The pinching mechanism applies a curvature factor:math:`\beta(\xi) = [\sin(\pi \xi / 2)]^{n_p}` that scales the stress only in quadrants II and IV (crack closure and reopening). The pinching is phenomenological: it does not model bond-slip mechanics with additional degrees of freedom, but modifies the effective stress-strain response to reproduce the stiffness degradation observed in structural elements where bond slip is significant. Recalibration of math:`\lambda` and math:`n_p` is required for different structural configurations.

   * The unloading stiffness is governed by:

     :math:`\frac{E'_u}{E'_s} = \alpha_u + (1 - \alpha_u) \frac{5.55}{5.55 + 1000|\varepsilon'_0|}`

     where :math:`\alpha_u` is the ``EuAsy`` parameter. Setting math:`\alpha_u = 0.82` recovers the original SteelDRC expression (Dodd and Restrepo, 1995; Carreño, 2018).


.. admonition:: Example

   The following constructs a SteelDRCV material with rate dependence and pinching enabled:

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            uniaxialMaterial SteelDRCV 1 200000 420 0.09 630 0.008 -viscousDamper 99.6 0.69 -lambda 1.5 -np 0.8 -EuAsy 0.80

      .. tab:: Python

         .. code-block:: python

            ops.uniaxialMaterial('SteelDRCV', 1, 200000, 420, 0.09, 630, 0.008, '-viscousDamper', 99.6, 0.69, '-lambda', 1.5, '-np', 0.8, '-EuAsy', 0.80)

   The following constructs a rate-independent SteelDRCV (equivalent to SteelDRC with calibratable unloading stiffness):

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            uniaxialMaterial SteelDRCV 2 200000 420 0.09 630 0.008 -viscousDamper 0 0.75 -lambda 0

      .. tab:: Python

         .. code-block:: python

            ops.uniaxialMaterial('SteelDRCV', 2, 200000, 420, 0.09, 630, 0.008, '-viscousDamper', 0, 0.75, '-lambda', 0)


**REFERENCES:**

.. [VelasquezBedoya2026] Velásquez-Bedoya, J. F. (2026). "A Rate-Dependent Constitutive Model for Reinforcing Steel with Pinching." Ph.D. Dissertation, Universidad Nacional de Colombia – Facultad de Minas.

.. [DoddRestrepo1995] Dodd, L. L., and Restrepo-Posada, J. I. (1995). "Model for predicting cyclic behavior of reinforcing steel." *Journal of Structural Engineering*, 121(3), 433-445.

.. [Carreno2018] Carreño, R. (2018). Ph.D. thesis, University of California San Diego.


----

Code Developed by: **Juan Fernando Velásquez Bedoya**, Universidad Nacional de Colombia and University of California San Diego. Based on SteelDRC by Rodrigo Carreño, University of California San Diego.
