.. _Concrete06:

Concrete06 Material
*******************

.. tabs::

   .. tab:: Tcl

      .. function:: uniaxialMaterial Concrete06 $matTag $fc $e0 $n $k $alpha1 $fcr $ecr $b $alpha2

   .. tab:: Python

      .. code-block:: python

         ops.uniaxialMaterial('Concrete06', matTag, fc, e0, n, k, alpha1, fcr, ecr, b, alpha2)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $matTag, |integer|, unique uniaxial material tag
   $fc, |float|, "concrete compressive strength (negative)"
   $e0, |float|, "strain at compressive strength (negative)"
   $n, |float|, compressive shape factor
   $k, |float|, post-peak compressive shape factor
   $alpha1, |float|, parameter for the compressive plastic strain
   $fcr, |float|, tensile strength
   $ecr, |float|, tensile strain at peak stress
   $b, |float|, exponent of the tension stiffening curve
   $alpha2, |float|, parameter for the tensile plastic strain


.. rubric:: Discussion

This command is used to construct a Concrete06 material, a uniaxial concrete model with tension stiffening and nonlinear unloading and reloading.

The compressive envelope is based on the Thorenfeldt curve, similar to Popovics [1]_:

.. math::

   \sigma = f_c \frac{n \, (\varepsilon/\varepsilon_0)}{n - 1 + (\varepsilon/\varepsilon_0)^{n k}}

The tensile envelope is linear up to cracking, :math:`\sigma = (f_{cr}/\varepsilon_{cr}) \, \varepsilon`, followed by the tension stiffening curve of Belarbi and Hsu [2]_:

.. math::

   \sigma = f_{cr} \left( \frac{\varepsilon_{cr}}{\varepsilon} \right)^b

The hysteretic rules in compression follow those of Concrete03, with linear unloading and reloading; the unloading stiffness in compression is 7.1% of the initial modulus, after Palermo and Vecchio [3]_. The compressive plastic strain is

.. math::

   \varepsilon_p = \varepsilon_{max} \left( 1 - e^{-\alpha_1 \varepsilon_{max} / \varepsilon_0} \right)

where :math:`\varepsilon_{max}` is the maximum compressive strain reached, and the tensile plastic strain has the same form, with :math:`\alpha_2` and the maximum tensile strain. In tension, a linear gap-closure path is followed after a reversal from tension to compression, which reduces the pinching of the response.

.. figure:: figures/Concrete06/Concrete06C.png
   :align: center
   :width: 60%

   Concrete06 material parameters

.. figure:: figures/Concrete06/Concrete06A.png
   :align: center
   :width: 60%

   Hysteretic rules: linear unloading and reloading to the plastic strain, and gap closure in tension

.. figure:: figures/Concrete06/Concrete06B.png
   :align: center
   :width: 60%

   Definition of the unloading and reloading paths

.. note::

   #. The compressive parameters, **$fc** and **$e0**, are negative.
   #. The unloading and reloading stiffnesses are limited to the initial stiffness.

.. admonition:: Example:

   The following example defines a Concrete06 material with a compressive strength of **3.0** at a strain of **0.002**, and a tensile strength of **0.3**.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            uniaxialMaterial Concrete06 1 -3.0 -0.002 2.0 1.0 0.32 0.3 0.00008 4.0 0.08

      .. tab:: Python

         .. code-block:: python

            ops.uniaxialMaterial('Concrete06', 1, -3.0, -0.002, 2.0, 1.0, 0.32, 0.3, 0.00008, 4.0, 0.08)

.. [1] Popovics, S. "A Numerical Approach to the Complete Stress-Strain Curve of Concrete", Cement and Concrete Research, 3(4), 583-599, 1973.
.. [2] Belarbi, H. and Hsu, T.C.C. "Constitutive Laws of Concrete in Tension and Reinforcing Bars Stiffened by Concrete", ACI Structural Journal, 91(4), 465-474, 1994.
.. [3] Palermo, D. and Vecchio, F.J. "Compression Field Modeling of Reinforced Concrete Subjected to Reversed Loading: Formulation", ACI Structural Journal, 100(5), 616-625, 2003.

Code Developed by: Leo Massone, University of Chile
