.. _VelNormalFrcDep:

Velocity and Normal Force Dependent Friction
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

This command is used to construct a VelNormalFrcDep friction model object, in which the coefficient of friction depends on both the sliding velocity :math:`v` and the normal force :math:`N`:

.. math::

   \mu_{slow} = a_{slow} N^{\, n_{slow} - 1}, \qquad \mu_{fast} = a_{fast} N^{\, n_{fast} - 1}

.. math::

   a = \alpha_0 + \alpha_1 N + \alpha_2 N^2

.. math::

   \mu = \mu_{fast} - \left( \mu_{fast} - \mu_{slow} \right) e^{-a |v|} \le \mathrm{maxMuFact} \cdot \mu_{fast}

The friction force :math:`\mu N` is therefore proportional to :math:`N^{n}`, so exponents less than 1 give a coefficient of friction that decreases as the normal force increases. If the normal force is zero or tensile, the coefficient of friction is set to :math:`\mathrm{maxMuFact} \cdot \mu_{fast}`.

.. tabs::

   .. tab:: Tcl

      .. function:: frictionModel VelNormalFrcDep $frnTag $aSlow $nSlow $aFast $nFast $alpha0 $alpha1 $alpha2 $maxMuFact

   .. tab:: Python

      .. code-block:: python

         ops.frictionModel('VelNormalFrcDep', frnTag, aSlow, nSlow, aFast, nFast, alpha0, alpha1, alpha2, maxMuFact)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $frnTag, |integer|, unique friction model tag
   $aSlow, |float|, constant for coefficient of friction at low velocity
   $nSlow, |float|, exponent for coefficient of friction at low velocity
   $aFast, |float|, constant for coefficient of friction at high velocity
   $nFast, |float|, exponent for coefficient of friction at high velocity
   $alpha0, |float|, constant rate parameter coefficient
   $alpha1, |float|, linear rate parameter coefficient
   $alpha2, |float|, quadratic rate parameter coefficient
   $maxMuFact, |float|, factor for determining the maximum coefficient of friction. This value prevents the friction coefficient from exceeding an unrealistic maximum value when the normal force becomes very small. The maximum friction coefficient is determined from :math:`\mu_{fast}`; that is :math:`\mu \le \mathrm{maxMuFact} \cdot \mu_{fast}`

.. admonition:: Example

   A friction model with coefficients of friction of 0.012 at low velocity and 0.018 at high velocity when the normal force equals ``$W``, exponents of 0.8 and 0.7, a constant transition rate of 25.0, and a maximum coefficient of friction of 3 times :math:`\mu_{fast}`.

   1. **Tcl Code**

   .. code-block:: tcl

      set W 1000.0
      frictionModel VelNormalFrcDep 1 [expr 0.012/pow($W,0.8-1.0)] 0.8 [expr 0.018/pow($W,0.7-1.0)] 0.7 25.0 0.0 0.0 3.0

   2. **Python Code**

   .. code-block:: python

      W = 1000.0
      ops.frictionModel('VelNormalFrcDep', 1, 0.012/W**(0.8-1.0), 0.8, 0.018/W**(0.7-1.0), 0.7, 25.0, 0.0, 0.0, 3.0)

Code Developed by: |andreas| at University of California, Berkeley.
