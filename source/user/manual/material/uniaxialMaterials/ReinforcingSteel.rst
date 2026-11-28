.. _ReinforcingSteel:

ReinforcingSteel Material
*************************

.. tabs::

   .. tab:: Tcl

      .. function:: uniaxialMaterial ReinforcingSteel $matTag $fy $fu $Es $Esh $esh $eult <-GABuck $lsr $beta $r $gamma> <-DMBuck $lsr $alpha> <-CMFatigue $Cf $alpha $Cd> <-IsoHard $a1 $limit> <-MPCurveParams $R1 $R2 $R3>

   .. tab:: Python

      .. code-block:: python

         ops.uniaxialMaterial('ReinforcingSteel', matTag, fy, fu, Es, Esh, esh, eult, '-GABuck', lsr, beta, r, gamma, '-CMFatigue', Cf, alpha, Cd, '-IsoHard', a1, limit, '-MPCurveParams', R1, R2, R3)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $matTag, |integer|, unique uniaxial material tag
   $fy, |float|, yield stress in tension
   $fu, |float|, ultimate stress in tension
   $Es, |float|, initial elastic tangent
   $Esh, |float|, tangent at the start of strain hardening
   $esh, |float|, strain at the start of strain hardening
   $eult, |float|, strain at the peak stress
   -GABuck $lsr $beta $r $gamma, |float|, "buckling model of Gomes and Appleton: slenderness ratio, amplification factor of the buckled curve, buckling reduction factor (0 no reduction to 1 full reduction), and buckling constant (optional: default = no buckling)"
   -DMBuck $lsr $alpha, |float|, "buckling model of Dhakal and Maekawa: slenderness ratio, and adjustment constant, 0.75 to 1.0 (optional: default = no buckling)"
   -CMFatigue $Cf $alpha $Cd, |float|, "Coffin-Manson fatigue and strength degradation: Coffin-Manson constants C and a, and cyclic strength reduction constant (optional: default = no fatigue)"
   -IsoHard $a1 $limit, |float|, "isotropic hardening by shortening of the yield plateau: hardening constant (suggested 4.3), and limit on the reduction, as the fraction of the original plateau remaining, 0.01 to 1.0 (optional: default = no reduction)"
   -MPCurveParams $R1 $R2 $R3, |float|, "parameters of the Menegotto-Pinto curves of the reversal branches (optional: default = 0.333 18.0 4.0)"


.. rubric:: Discussion

This command is used to construct a ReinforcingSteel material, based on the uniaxial steel model of Chang and Mander [1]_, with additional reversal memory (10 branches by default), so that the cycle counting matches rainflow counting.

* **Backbone:** the backbone is defined in natural (true) stress and strain, so one curve describes both tension and compression, which differ in engineering stress and strain; small strains are assumed [2]_. Softening beyond :math:`\varepsilon_{ult}` (necking) is not modeled, although some softening appears in tension due to the reduction of area.
* **Buckling:** either the model of Gomes and Appleton [3]_ or that of Dhakal and Maekawa [4]_ can be used, both based on the slenderness ratio :math:`l_{sr}` of the bar, the unsupported length divided by the bar diameter.
* **Fatigue and degradation:** the Coffin-Manson relation is used for the plastic strain amplitude, and the damage is accumulated with Miner's rule. When the damage reaches 1.0 the bar fractures and the strength drops rapidly to zero. The strength is degraded linearly with the damage. A larger :math:`C_f` increases the number of cycles to failure; a larger :math:`C_d` reduces the strength degradation.
* **Isotropic hardening:** modeled by shortening the yield plateau as a function of the accumulated plastic strain, on the outer branches only.

The fatigue damage is computed from the plastic strain amplitude of each half cycle, :math:`\Delta \varepsilon_p`, where the plastic strain is :math:`\varepsilon_p = \varepsilon_t - \sigma_t / E_s`, using the Coffin-Manson relation and Miner's rule:

.. math::

   D = \sum \left( \frac{\Delta \varepsilon_p}{C_f} \right)^{1/\alpha}

The strength is reduced linearly with the damage, :math:`\phi_{SR} = K_1 D`, which can be written in terms of the cyclic strength reduction constant :math:`C_d` as

.. math::

   \phi_{SR} = \sum \left( \frac{\Delta \varepsilon_p}{C_d} \right)^{1/\alpha}, \qquad C_d = \frac{C_f}{K_1^{\alpha}}

.. figure:: figures/ReinforcingSteel/ReinfSteel2430.png
   :align: center
   :width: 60%

   Material constants

.. figure:: figures/ReinforcingSteel/ReinfSteel2431.png
   :align: center
   :width: 60%

   Definition of the slenderness ratio

.. figure:: figures/ReinforcingSteel/ReinfSteel2432.png
   :align: center
   :width: 60%

   Buckling parameters

.. figure:: figures/ReinforcingSteel/ReinfSteel2435.png
   :align: center
   :width: 60%

   Effect of sample parameters in the Gomes and Appleton buckling model (left: beta = 1.0, r = 0.4, gamma = 0.5; right: beta = 2.0, r = 0.0, gamma = 0.5)

.. figure:: figures/ReinforcingSteel/ReinfSteel2436.png
   :align: center
   :width: 60%

   Effect of the suggested parameters in the Dhakal and Maekawa buckling model

.. figure:: figures/ReinforcingSteel/ReinfSteel2438.png
   :align: center
   :width: 60%

   Coffin-Manson constants

.. figure:: figures/ReinforcingSteel/ReinfSteel2439.png
   :align: center
   :width: 60%

   Half-cycle terms

.. figure:: figures/ReinforcingSteel/ReinfSteel2442.png
   :align: center
   :width: 60%

   Strength reduction

.. figure:: figures/ReinforcingSteel/ReinfSteel2446.png
   :align: center
   :width: 60%

   Examples of the fatigue and degradation parameters

.. note::

   #. Suggested starting values for the fatigue parameters, from tests on bars with a slenderness ratio of 6 [5]_, are :math:`a = 0.506`, :math:`C_f = 0.26` and :math:`C_d = 0.389`. The data are limited, and the parameters should be calibrated for bars embedded in concrete.
   #. Only one buckling model can be used: if both are given, the last one is used.
   #. This material can be computationally expensive, which can affect the performance of large models.

.. admonition:: Example:

   The following example defines a ReinforcingSteel material in ksi units, then the same with Gomes-Appleton buckling, fatigue and yield plateau reduction.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            uniaxialMaterial ReinforcingSteel 1 60.0 90.0 29000.0 1200.0 0.01 0.12
            uniaxialMaterial ReinforcingSteel 2 60.0 90.0 29000.0 1200.0 0.01 0.12 -GABuck 6.0 1.0 0.4 0.5 -CMFatigue 0.26 0.506 0.389 -IsoHard 4.3 0.01

      .. tab:: Python

         .. code-block:: python

            ops.uniaxialMaterial('ReinforcingSteel', 1, 60.0, 90.0, 29000.0, 1200.0, 0.01, 0.12)
            ops.uniaxialMaterial('ReinforcingSteel', 2, 60.0, 90.0, 29000.0, 1200.0, 0.01, 0.12, '-GABuck', 6.0, 1.0, 0.4, 0.5, '-CMFatigue', 0.26, 0.506, 0.389, '-IsoHard', 4.3, 0.01)

.. [1] Chang, G. and Mander, J. "Seismic Energy Based Fatigue Damage Analysis of Bridge Columns: Part I - Evaluation of Seismic Capacity", NCEER Technical Report 94-0006, 1994.
.. [2] Dodd, L. and Restrepo-Posada, J. "Model for Predicting Cyclic Behavior of Reinforcing Steel", Journal of Structural Engineering, ASCE, 121(3), 433-445, 1995.
.. [3] Gomes, A. and Appleton, J. "Nonlinear Cyclic Stress-Strain Relationship of Reinforcing Bars Including Buckling", Engineering Structures, 19(10), 822-826, 1997.
.. [4] Dhakal, R. and Maekawa, K. "Modeling for Postyield Buckling of Reinforcement", Journal of Structural Engineering, ASCE, 128(9), 1139-1147, 2002.
.. [5] Brown, J. and Kunnath, S.K. "Low Cycle Fatigue Behavior of Longitudinal Reinforcement in Reinforced Concrete Bridge Columns", NCEER Technical Report 00-0007, 2000.

Code Developed by: Jon Mohle and Sashi Kunnath, University of California, Davis
