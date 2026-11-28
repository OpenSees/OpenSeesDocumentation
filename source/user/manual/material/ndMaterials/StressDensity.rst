.. _StressDensity:

StressDensity Material
**********************

.. tabs::

   .. tab:: Tcl

      .. function:: nDMaterial stressDensity $matTag $mDen $eNot $A $n $nu $a1 $b1 $a2 $b2 $a3 $b3 $fd $muNot $muCyc $sc $M $patm <$ssl1 ... $ssl10 $hsl <$p1 ... $p10 <$alpha11 ... >>>

   .. tab:: Python

      .. code-block:: python

         ops.nDMaterial('stressDensity', matTag, mDen, eNot, A, n, nu, a1, b1, a2, b2, a3, b3, fd, muNot, muCyc, sc, M, patm, <*ssl, hsl, <*p, ...>>)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $matTag, |integer|, unique nD material tag
   $mDen, |float|, mass density
   $eNot, |float|, initial void ratio
   $A, |float|, constant of the elastic shear modulus
   $n, |float|, pressure exponent of the elastic shear modulus
   $nu, |float|, Poisson ratio
   $a1 $b1, |float|, "peak stress ratio: etaMax = a1 + b1 Is"
   $a2 $b2, |float|, "maximum shear modulus: Gn_max = a2 + b2 Is"
   $a3 $b3, |float|, "minimum shear modulus: Gn_min = a3 + b3 Is"
   $fd, |float|, degradation constant
   $muNot, |float|, dilatancy coefficient (monotonic)
   $muCyc, |float|, dilatancy coefficient (cyclic)
   $sc, |float|, dilatancy strain
   $M, |float|, critical state stress ratio
   $patm, |float|, "atmospheric pressure, in the units used"
   $ssl1 ... $ssl10 $hsl, |float|, "optional: void ratios of the quasi steady state line (QSS) at the 10 reference pressures, and of the upper reference line (UR) at all pressures; all 11 must be given"
   $p1 ... $p10, |float|, "optional: the 10 reference pressures of the QSS line; all 10 must be given"
   $alpha11 ..., |float|, "optional: the 6 components of the initial backstress tensor"


.. rubric:: Discussion

This command is used to construct a StressDensity material, a two-dimensional and three-dimensional sand model based on the state concept of Cubrinovski and Ishihara [1]_ [2]_, implemented by Das [3]_, in which the response depends on the state index :math:`I_s`, a function of the void ratio and the confining pressure.

.. note::

   #. **StressDensity** and **StressDensityModel** are other names for this material. In Python versions up to 3.8.0, only **StressDensityModel** is accepted.
   #. The material has an elastic stage, for the application of gravity, and a plastic stage, set with the **updateMaterialStage** command.

.. admonition:: Example:

   The following example defines a sand material, in kPa units, with the default state lines.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            nDMaterial stressDensity 1 1.8 0.8 250.0 0.6 0.1 0.58 0.023 230.0 65.0 79.0 16.0 4.0 0.22 0.0 0.0055 0.607 98.1

      .. tab:: Python

         .. code-block:: python

            ops.nDMaterial('stressDensity', 1, 1.8, 0.8, 250.0, 0.6, 0.1, 0.58, 0.023, 230.0, 65.0, 79.0, 16.0, 4.0, 0.22, 0.0, 0.0055, 0.607, 98.1)

.. [1] Cubrinovski, M. and Ishihara, K. "Modelling of Sand Behaviour Based on State Concept", Soils and Foundations, 38(3), 115-127, 1998.
.. [2] Cubrinovski, M. and Ishihara, K. "State Concept and Modified Elastoplasticity for Sand Modelling", Soils and Foundations, 38(4), 213-225, 1998.
.. [3] Das, S. "Three Dimensional Formulation for the Stress-Strain-Dilatancy Elasto-Plastic Constitutive Model for Sand Under Cyclic Behaviour", Master Thesis, University of Canterbury, 2014.

Code Developed by: Saumyasuchi Das, University of Canterbury
