.. _ReinforcingSteel:

ReinforcingSteel Material
*************************

.. tabs::

   .. tab:: Tcl

      .. function:: uniaxialMaterial ReinforcingSteel $matTag $fy $fu $Es $Esh $esh $eult <-GABuck $lsr $beta $r $gamma> <-DMBuck $lsr <$alpha>> <-CMFatigue $Cf $alpha $Cd> <-IsoHard <$a1 <$limit>>> <-MPCurveParams $R1 $R2 $R3>

   .. tab:: Python

      .. code-block:: python

         ops.uniaxialMaterial('ReinforcingSteel', matTag, fy, fu, Es, Esh, esh, eult, '-GABuck', lsr, beta, r, gamma, '-CMFatigue', Cf, alpha, Cd, '-IsoHard', a1, limit, '-MPCurveParams', R1, R2, R3)
         ops.uniaxialMaterial('ReinforcingSteel', matTag, fy, fu, Es, Esh, esh, eult, '-DMBuck', lsr, alpha)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $matTag, |integer|, unique uniaxial material tag
   $fy, |float|, yield stress in tension
   $fu, |float|, "ultimate stress in tension, not smaller than $fy"
   $Es, |float|, initial elastic tangent
   $Esh, |float|, "tangent at the start of strain hardening, not negative and smaller than $Es"
   $esh, |float|, "strain at the start of strain hardening; with $fy/$Es there is no yield plateau, and a smaller value is replaced by $fy/$Es with a warning"
   $eult, |float|, "strain at the peak stress, larger than $esh"
   -GABuck $lsr $beta $r $gamma, |float|, "buckling model of Gomes and Appleton: slenderness ratio, amplification factor of the buckled curve (larger than 0), factor that reduces the effect of buckling (0 for full buckling to 1 for no buckling), and buckling constant (optional: default = no buckling)"
   -DMBuck $lsr $alpha, |float|, "buckling model of Dhakal and Maekawa: slenderness ratio, and adjustment constant, 0.75 to 1.0 (default 1.0) (optional: default = no buckling)"
   -CMFatigue $Cf $alpha $Cd, |float|, "Coffin-Manson fatigue and strength degradation: Coffin-Manson constants C and a, and cyclic strength reduction constant (optional: default = no fatigue)"
   -IsoHard $a1 $limit, |float|, "isotropic hardening by shortening of the yield plateau: hardening constant (default 4.3), and limit on the reduction, as the fraction of the original plateau remaining, larger than 0 and up to 1.0 (default 0.01) (optional: default = no reduction)"
   -MPCurveParams $R1 $R2 $R3, |float|, "parameters of the Menegotto-Pinto curves of the reversal branches (optional: default = 0.333 18.0 4.0)"


.. rubric:: Discussion

This command is used to construct a ReinforcingSteel material, based on the uniaxial steel model of Chang and Mander [1]_, with additional reversal memory (10 branches by default), so that the cycle counting matches rainflow counting.

* **Backbone:** the backbone is defined in natural (true) stress and strain, so one curve describes both tension and compression, which differ in engineering stress and strain; small strains are assumed [2]_. Softening beyond :math:`\varepsilon_{ult}` (necking) is not modeled, although some softening appears in tension due to the reduction of area.
* **Buckling:** either the model of Gomes and Appleton [3]_ or that of Dhakal and Maekawa [4]_ can be used, both based on the slenderness ratio :math:`l_{sr}` of the bar, the unsupported length divided by the bar diameter. Buckling starts from the strain at which the stress is zero after unloading from tension.
* **Fatigue and degradation:** the Coffin-Manson relation is used for the plastic strain amplitude, and the damage is accumulated with Miner's rule. When the damage exceeds 1.0 the strength drops to zero within a further damage of 0.04, and a warning with the material tag is printed once. With :math:`C_d = 0` the strength is not degraded before that. The strength is degraded linearly with the damage. A larger :math:`C_f` increases the number of cycles to failure; a larger :math:`C_d` reduces the strength degradation.
* **Isotropic hardening:** modeled by shortening the yield plateau as a function of the accumulated plastic strain. The length is updated when an envelope is left, so small cycles within an unloading or reloading branch do not change the next envelope.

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

The following figures were calculated with :math:`f_y = 420` MPa, :math:`f_u = 630` MPa, :math:`E_s = 200000` MPa, :math:`E_{sh} = 8000` MPa, :math:`\varepsilon_{sh} = 0.01` and :math:`\varepsilon_{ult} = 0.10`.

.. figure:: figures/ReinforcingSteel/monotonic_buckling.svg
   :align: center
   :width: 100%

   Buckling in monotonic compression: (a) effect of beta and r in the Gomes and Appleton model; (b) effect of the slenderness ratio in the Dhakal and Maekawa model, with points calculated separately from equations (2) and (3) of their paper

.. figure:: figures/ReinforcingSteel/cyclic_options.svg
   :align: center
   :width: 100%

   Cyclic response with each option, compared with the material without options: (a) shortening of the yield plateau, last loading after ten cycles of 0.6 % strain; (b) Gomes and Appleton buckling; (c) Dhakal and Maekawa buckling; (d) fatigue with strength degradation and fracture

.. figure:: figures/ReinforcingSteel/white_noise.svg
   :align: center
   :width: 100%

   Response to white noise of 200 pulses, after the `OpenSees Digital tests <https://openseesdigital.com/white-noise/uniaxial/>`_: (a) strain history; (b) Gomes and Appleton buckling; (c) Dhakal and Maekawa buckling

.. note::

   #. Suggested starting values for the fatigue parameters, from tests on bars with a slenderness ratio of 6 [5]_, are :math:`a = 0.506`, :math:`C_f = 0.26` and :math:`C_d = 0.389`. The data are limited, and the parameters should be calibrated for bars embedded in concrete.
   #. Only one buckling model can be used: if both are given, the last one is used and a warning is printed.
   #. This material can be computationally expensive, which can affect the performance of large models.
   #. The slope of the curve changes suddenly where buckling starts and, with ``-DMBuck``, where the stress changes sign after buckling. If a step does not converge there, a smaller step or the ``NewtonLineSearch`` or ``KrylovNewton`` algorithm can help.
   #. With ``-CMFatigue``, the plastic strain of a half cycle is measured from the largest strain reached so far. If an envelope is left at a smaller strain, the damage increases suddenly at the reversal. The effect on the stress is usually small, but if the damage is close to 1.0 the bar can fracture at the reversal.
   #. The buckling models have not been compared with laboratory tests of buckling bars in cyclic loading for this page.
   #. A model with this material that was saved with the ``database`` command in an earlier version of OpenSees cannot be restored.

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
