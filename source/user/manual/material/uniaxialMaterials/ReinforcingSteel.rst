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
   :widths: 14, 8, 40

   $matTag, |integer|, unique uniaxial material tag
   $fy, |float|, yield stress in tension
   $fu, |float|, "ultimate stress in tension, not smaller than $fy"
   $Es, |float|, initial elastic tangent
   $Esh, |float|, "tangent at the start of strain hardening, not negative and smaller than $Es"
   $esh, |float|, "strain at the start of strain hardening; with $fy/$Es there is no yield plateau, and a smaller value is replaced by $fy/$Es with a warning"
   $eult, |float|, "strain at the peak stress, larger than $esh"
   -GABuck ..., |string|, "buckling model of Gomes and Appleton (optional: default = no buckling)"
   -DMBuck ..., |string|, "buckling model of Dhakal and Maekawa (optional: default = no buckling)"
   -CMFatigue ..., |string|, "Coffin-Manson fatigue and strength degradation (optional: default = no fatigue)"
   -IsoHard ..., |string|, "isotropic hardening by shortening of the yield plateau (optional: default = no shortening)"
   -MPCurveParams ..., |string|, "parameters of the Menegotto-Pinto curves of the reversal branches (optional)"

The options have the following values:

.. csv-table::
   :header: "Option", "Argument", "Type", "Limits", "Description"
   :widths: 17, 9, 8, 13, 43

   -GABuck, $lsr, |float|, ":math:`\ge 0`", "slenderness ratio of the bar, the unsupported length divided by the diameter; 0 for no buckling"
   , $beta, |float|, ":math:`> 0`", "amplification factor of the buckled curve, usually 1.0"
   , $r, |float|, "0 to 1", "factor that reduces the effect of buckling: 0 for full buckling, 1 for no buckling, and linear interpolation between the two"
   , $gamma, |float|, ":math:`\ge 0`", "buckling constant that gives the reference stress, usually 0.5"
   -DMBuck, $lsr, |float|, ":math:`\ge 0`", "slenderness ratio of the bar; 0 for no buckling"
   , $alpha, |float|, "0.75 to 1.0", "adjustment constant: 0.75 for elastic-perfectly plastic steel, 1.0 for steel with linear hardening (optional: default = 1.0)"
   -CMFatigue, $Cf, |float|, ":math:`\ge 0`", "Coffin-Manson constant C, for example 0.26; 0 for no fatigue"
   , $alpha, |float|, ":math:`> 0`", "Coffin-Manson constant a, for example 0.506"
   , $Cd, |float|, ":math:`\ge 0`", "cyclic strength reduction constant, for example 0.389; 0 for fracture without strength degradation before it"
   -IsoHard, $a1, |float|, ":math:`\ge 0`", "hardening constant; 0 for no shortening (optional: default = 4.3)"
   , $limit, |float|, "above 0, up to 1", "smallest remaining fraction of the yield plateau; 1 for no shortening (optional: default = 0.01)"
   -MPCurveParams, $R1, |float|, ":math:`\ge 0`", "exponent :math:`R_1` (default 1/3)"
   , $R2, |float|, ":math:`> 0`", "factor :math:`R_2` (default 18.0)"
   , $R3, |float|, ":math:`\ge 0`", "factor :math:`R_3` (default 4.0)"

Values outside these limits, and values that are not finite numbers, are rejected with an error message, and the material is not created. Only one buckling model can be used: if both are given, the last one is used and a warning is printed.


Description
-----------

This command is used to construct a ReinforcingSteel material, based on the uniaxial steel model of Chang and Mander [1]_ and described by Kunnath et al. [6]_, for reinforcing bars in reinforced concrete fiber sections. It remembers up to 28 nested reversals. Within this limit the cycle counting matches rainflow counting (see `Notes`_).

* **Backbone:** the backbone is defined in natural (true) stress and strain, so one curve describes both tension and compression, which differ in engineering stress and strain [2]_. Softening beyond :math:`\varepsilon_{ult}` (necking) is not modeled.
* **Buckling:** either the model of Gomes and Appleton [3]_ or that of Dhakal and Maekawa [4]_ can be used, both based on the slenderness ratio :math:`l_{sr}` of the bar. Buckling is measured from the strain at which the stress is zero after unloading from tension.
* **Fatigue and degradation:** the Coffin-Manson relation is used for the plastic strain of each half cycle, from one reversal to the next, and the damage is accumulated with Miner's rule. The strength is degraded linearly with the damage. When the damage exceeds 1.0, the strength drops to zero within a further damage of 0.04, and a warning with the material tag is printed once. A larger :math:`C_f` increases the number of cycles to failure; a larger :math:`C_d` reduces the strength degradation.
* **Isotropic hardening:** modeled by shortening the yield plateau as a function of the accumulated plastic strain. A sub-loop that returns to the branch that it left does not change the next envelope.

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

   Strain and stress of a half cycle

.. figure:: figures/ReinforcingSteel/ReinfSteel2439.png
   :align: center
   :width: 60%

   Coffin-Manson constants

.. figure:: figures/ReinforcingSteel/ReinfSteel2442.png
   :align: center
   :width: 60%

   Strength reduction


Equations
---------

Symbols with a prime are natural values, and those without a prime are engineering values.

Natural stress and strain
^^^^^^^^^^^^^^^^^^^^^^^^^

The engineering strain :math:`\varepsilon` and stress :math:`\sigma` are changed to natural strain and true stress, with the assumption of constant volume:

.. math::

   \varepsilon' = \ln(1 + \varepsilon), \qquad \sigma' = \sigma\,(1 + \varepsilon)

The backbone is symmetric in these values. The engineering stress is therefore larger in compression than in tension, for example 1.094 times at a strain of 4 % for the steel in the figures below.

Backbone
^^^^^^^^

The input values give the following natural values:

.. math::

   \begin{aligned}
   \varepsilon'_y &= \ln(1 + f_y/E_s), & f'_y &= f_y\,(1 + f_y/E_s), & E'_s &= f'_y/\varepsilon'_y \\
   \varepsilon'_{sh} &= \ln(1 + \varepsilon_{sh}), & f'_{sh} &= f_y\,(1 + \varepsilon_{sh}), & E'_{yp} &= \frac{f'_{sh} - f'_y}{\varepsilon'_{sh} - \varepsilon'_y} \\
   \varepsilon'_u &= \ln(1 + \varepsilon_{ult}), & E'_{su} &= f_u\,(1 + \varepsilon_{ult}), & f'_{su} &= E'_{su}\,(1 - \varepsilon'_u + \varepsilon'_{sh})
   \end{aligned}

For a strain :math:`\varepsilon' > 0` the backbone has four parts. In compression the stress has the opposite sign.

* **Elastic part and yield plateau:** a smooth curve from the slope :math:`E'_s` to the line of the yield plateau, :math:`f'_0 + E'_{yp}\,\varepsilon'` with :math:`f'_0 = f'_y - E'_{yp}\,\varepsilon'_y`:

  .. math::

     \sigma'_1 = \varepsilon' \left[ E'_{yp} + \frac{E'_s - E'_{yp}}{(1 + x^{10})^{1/10}} \right], \qquad x = \frac{(E'_s - E'_{yp})\,\varepsilon'}{f'_0}

  The yielding is therefore gradual. For the steel in the figures below the stress is 392 MPa at :math:`f_y/E_s` and 419 MPa at a strain of 0.3 %, for :math:`f_y = 420` MPa.

* **Strain hardening,** up to :math:`\varepsilon'_u`: the height of the hardening curve :math:`\sigma'_2` above the line of the plateau is added to the first curve:

  .. math::

     \begin{aligned}
     \sigma' &= \sigma'_1 + \sigma'_2 - f'_0 - E'_{yp}\,\varepsilon' \\
     \sigma'_2 &= f'_{sh} + E'_{su}\,(\varepsilon' - \varepsilon'_{sh}) + (f'_{su} - f'_{sh}) \left[ 1 - \left( \frac{\varepsilon'_u - \varepsilon'}{\varepsilon'_u - \varepsilon'_{sh}} \right)^p \right] \\
     p &= E'_{sh}\,\frac{\varepsilon'_u - \varepsilon'_{sh}}{f'_{su} - f'_{sh}}, \qquad E'_{sh} = E_{sh}\,(1 + \varepsilon_{sh})^2 + f'_{sh} - E'_{su}
     \end{aligned}

* **Transition to hardening:** near :math:`\varepsilon'_{sh}` the added height is a parabola, which ends at most 0.0002 after :math:`\varepsilon'_{sh}`, so that the stress and the tangent are continuous.
* **Beyond the peak:** the slope :math:`E'_{su}` is constant. In tension the engineering stress then stays close to :math:`f_u` (0.1 % lower at a strain of 15 % for the steel in the figures). In compression it continues to increase.

Special cases:

* If :math:`\varepsilon_{sh} = f_y/E_s`, there is no yield plateau. The first curve then goes from the elastic slope directly to the initial slope of the hardening.
* If :math:`E_{sh}` is so small that :math:`p < 1`, the curve would become steeper before the peak. A straight line in natural stress and strain from the start of hardening to the peak is used instead, so the initial slope is larger than :math:`E_{sh}`.
* With :math:`f_u = f_y` and :math:`E_{sh} = 0` the steel is elastic-perfectly plastic in tension.

Reversal branches
^^^^^^^^^^^^^^^^^

Unloading, reloading and sub-loops follow Menegotto-Pinto curves from the reversal point :math:`a` to the target point :math:`b`:

.. math::

   \sigma' = \sigma'_a + E'_a\,(\varepsilon' - \varepsilon'_a) \left[ Q + \frac{1 - Q}{(1 + x^R)^{1/R}} \right], \qquad
   x = \left| \frac{E'_a\,(\varepsilon' - \varepsilon'_a)}{\sigma'_{ch} - \sigma'_a} \right|

The exponent decreases with the length of the branch, so long branches are more rounded. Its parameters are the values of ``-MPCurveParams``:

.. math::

   R = \left( \frac{f'_y}{E'_s} \right)^{R_1} R_2\,\big(1 - R_3\,|\varepsilon'_b - \varepsilon'_a|\big)

The slope at the reversal decreases with the largest strain :math:`\varepsilon'_{max}` (absolute value) reached on an envelope, an effect that is also included in the model of Dodd and Restrepo-Posada [2]_:

.. math::

   E'_a = E'_s \left( 0.82 + \frac{1}{5.55 + 1000\,\varepsilon'_{max}} \right)

:math:`Q` and :math:`\sigma'_{ch}` are calculated so that the curve passes through point :math:`b` with the slope :math:`E'_b` there. With the slope of the chord :math:`E'_{sec} = (\sigma'_b - \sigma'_a)/(\varepsilon'_b - \varepsilon'_a)` and a number :math:`q` between 0 and 1:

.. math::

   \begin{aligned}
   \frac{q\,(1 - q^R)}{1 - q} &= \frac{E'_{sec} - E'_b}{E'_a - E'_{sec}} \\
   Q &= \frac{E'_{sec}/E'_a - q}{1 - q} \\
   \sigma'_{ch} &= \sigma'_a + E'_a\,(\varepsilon'_b - \varepsilon'_a)\,\frac{q}{(1 - q^R)^{1/R}}
   \end{aligned}

The first equation has no units, so the result is the same in any system of units.

Isotropic hardening
^^^^^^^^^^^^^^^^^^^

With ``-IsoHard`` the strain at the start of hardening decreases, in tension and compression equally:

.. math::

   \varepsilon_{sh,1} = \varepsilon_y + \max\big(limit,\; 1 - a_1\,\varepsilon_p\big)\,(\varepsilon_{sh} - \varepsilon_y), \qquad \varepsilon_y = f_y/E_s

where :math:`\varepsilon_p` is the plastic strain summed over all half cycles, less the largest plastic strain reached on an envelope. It also includes, in advance, an estimate of the half cycle up to the target point of the new branch, so the plateau is shorter already after the first reversal. The length is calculated at a reversal from an envelope or from a branch that leads to one. If a sub-loop returns to the branch that it left, the previous length is used again.

Buckling
^^^^^^^^

Both models change the stress :math:`\sigma'` of the curves above and use the strain :math:`e` measured from :math:`\varepsilon'_0`, the strain at which the stress is zero after unloading from tension. It is zero before the first reversal from tension, and after that it can only increase:

.. math::

   e = \varepsilon' - \varepsilon'_0, \qquad \varepsilon'_0 = \max\left( \varepsilon'_0,\; \varepsilon'_a - \sigma'_a/E'_s \right)

**Gomes and Appleton** (``-GABuck``), for :math:`e < 0`:

.. math::

   \begin{aligned}
   \sigma'_b &= f_{ref} - \frac{\eta + \gamma}{1 + \gamma}\,(f_{ref} - \sigma'), & f_{ref} &= \gamma\,f'_{su} \\
   \eta &= \min(f_b, 1)\;s\;(1 - r) + r, & f_b &= \frac{\beta}{3 \pi\,l_{sr}} \sqrt{\frac{32}{-e}}
   \end{aligned}

where :math:`s = 1 - 0.1\,\max\left(0,\; 1 - 4\,|f_b - 1|\right)` rounds the corner at :math:`f_b = 1`. The reduction starts at :math:`f_b = 1.25`, which is :math:`e \approx -0.23\,(\beta/l_{sr})^2`, for example -0.23 % for :math:`l_{sr} = 10` and :math:`\beta = 1`. With :math:`r = 1` the curve without buckling is obtained.

**Dhakal and Maekawa** (``-DMBuck``), for :math:`e < -\varepsilon'_y`:

.. math::

   \sigma'_b = \sigma' - (1 - \phi)\,\sigma'_{env}(e)\,\frac{g(\sigma')}{g(\sigma'_{env}(e))}, \qquad
   g(s) = w\,\ln\!\left(1 + \exp\!\left(\frac{f_{ref} - s}{w}\right)\right)

with :math:`f_{ref} = 0.50\,f'_y`, :math:`w = 0.25\,f'_y`, and

.. math::

   \phi =
   \begin{cases}
   1 - \left( 1 - \dfrac{f^*}{f^*_L} \right) \dfrac{e + \varepsilon'_y}{\varepsilon^* + \varepsilon'_y}, & e \ge \varepsilon^* \\[12pt]
   \min\left( 1,\; \dfrac{\min\left( -0.2\,f'_y,\; f^* - 0.02\,E'_s\,(e - \varepsilon^*) \right)}{\sigma'_{env}(e)} \right), & e < \varepsilon^*
   \end{cases}

where :math:`\sigma'_{env}` is the backbone, and

.. math::

   \begin{aligned}
   \lambda &= l_{sr}\,\sqrt{2000\,\varepsilon'_y}, & \varepsilon^* &= -\max(7,\; 55 - 2.3\,\lambda)\,\varepsilon'_y \\
   f^*_L &= \sigma'_{env}(\varepsilon^*), & f^* &= \min\left( -0.2\,f'_y,\; f^*_L\,\min\left( 1,\; \alpha\,(1.1 - 0.016\,\lambda) \right) \right)
   \end{aligned}

For :math:`E_s = 200` GPa, :math:`\lambda` is practically equal to the parameter :math:`l_{sr}\sqrt{f_y/100}` of the paper, with :math:`f_y` in MPa. In monotonic compression (:math:`\sigma' = \sigma'_{env}(e)`), :math:`g/g = 1` so :math:`\sigma'_b = \phi\,\sigma'_{env}` reproduces equations (2) and (3) of the paper identically, including the residual stress of :math:`-0.2\,f'_y`. On unloading from buckled compression into tension, the :math:`C^\infty` softplus factor :math:`g(\sigma')` eliminates any slope kink at :math:`\sigma = 0` with realistic degraded unloading stiffness, while vanishing exponentially in full tension (:math:`\sigma' \gg f_{ref}`) so tensile branches remain undistorted. For the steel in the figures, a bar with :math:`l_{sr} \le 4` loses almost no strength up to a strain of 2.5 %, and from :math:`l_{sr} = 10` on the compressive strength is about equal to the yield stress.

Both models use the backbone with the full yield plateau, also with ``-IsoHard``.

Fatigue and strength degradation
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The damage is calculated from the plastic strain :math:`\Delta\varepsilon_p` of each half cycle with the Coffin-Manson relation and Miner's rule. :math:`\Delta\varepsilon_p` is the whole range from one reversal to the next, not half of it, and :math:`C_f` and :math:`C_d` must be given for this range. The plastic strain is the strain less the elastic part, :math:`\varepsilon_p = \varepsilon_t - \sigma_t/E_s`, in natural values:

.. math::

   D = \sum \left( \frac{\Delta \varepsilon_p}{C_f} \right)^{1/\alpha}

The strength is reduced linearly with the damage, :math:`\phi_{SR} = K_1 D`, which can be written in terms of the cyclic strength reduction constant :math:`C_d` as

.. math::

   \phi_{SR} = \sum \left( \frac{\Delta \varepsilon_p}{C_d} \right)^{1/\alpha}, \qquad C_d = \frac{C_f}{K_1^{\alpha}}

The stress is multiplied by

.. math::

   s_f(D) =
   \begin{cases}
   \max(0,\; 1 - \phi_{SR}), & D \le 1.0 \\[4pt]
   \max(0,\; 1 - \phi_{SR})\,\big(1 - 3t^2 + 2t^3\big), & 1.0 < D < 1.04,\quad t = \dfrac{D - 1.0}{0.04} \\[6pt]
   0, & D \ge 1.04
   \end{cases}

With :math:`C_d = 0`, :math:`\phi_{SR} = 0`. For :math:`D \le 1.0` this is identical to linear degradation, while the cubic Hermite ramp on :math:`D \in [1.0, 1.04]` makes both :math:`s_f` and :math:`ds_f/dD` continuous at :math:`D = 1.0` and :math:`D = 1.04`, removing the sharp slope corner at the start of fracture so Newton iterations converge smoothly when multiple bars fracture simultaneously. With :math:`C_f = 0.26`, :math:`\alpha = 0.506` and :math:`C_d = 0`, the steel in the figures breaks in half cycle 58 for strains of ±2 %, 25 for ±3 % and 14 for ±4 %.

The half cycle of an envelope continues when a sub-loop returns to it, and the reversal point on each envelope is tracked separately from the historical peak strain so that variable-amplitude reversals from an envelope below the previous extreme have no jump in damage or stress. Fracture is decided in the trial state and becomes permanent only when the step is committed, so an iteration with a large strain that is abandoned cannot break the bar.

Stress and tangent
^^^^^^^^^^^^^^^^^^

The engineering stress and its derivative, which is the tangent for all options, follow from the stress after buckling :math:`\sigma'_b` (equal to :math:`\sigma'` without buckling), its derivative :math:`E'_b = d\sigma'_b/d\varepsilon'` and the factor :math:`s_f`:

.. math::

   \sigma = \frac{\sigma'_b\,s_f}{1 + \varepsilon}, \qquad
   E_t = \frac{d\sigma}{d\varepsilon} = \frac{(E'_b - \sigma'_b)\,s_f + \sigma'_b\,\dfrac{d s_f}{d\varepsilon'}}{(1 + \varepsilon)^2}


Response of the material
------------------------

The following figures were calculated with :math:`f_y = 420` MPa, :math:`f_u = 630` MPa, :math:`E_s = 200000` MPa, :math:`E_{sh} = 8000` MPa, :math:`\varepsilon_{sh} = 0.01` and :math:`\varepsilon_{ult} = 0.10`, unless another value is given. "Updated" is the present version of the material, and "original" is the version before the changes listed in `Changes from earlier versions`_.

.. figure:: figures/ReinforcingSteel/backbone_comparison.svg
   :align: center
   :width: 100%

   Backbone: (a) tension and compression, compared with other steel materials; (b) special cases: no yield plateau, small :math:`E_{sh}`, and elastic-perfectly plastic steel. The inset shows the tangent at the start of hardening, which has a jump of 714 MPa in the original version

.. figure:: figures/ReinforcingSteel/cyclic_comparison.svg
   :align: center
   :width: 100%

   Cyclic response: (a) compared with SteelDRC and Steel02; (b) effect of ``-IsoHard`` for a steel with a longer yield plateau, :math:`\varepsilon_{sh} = 0.02`, in cycles of 0.4 % to 1.2 % and loading to 4 %: hardening starts earlier

.. figure:: figures/ReinforcingSteel/cyclic_options.svg
   :align: center
   :width: 100%

   Cyclic response with each option, compared with the material without options: (a) shortening of the yield plateau, last loading after ten cycles of 0.6 % strain; (b) Gomes and Appleton buckling; (c) Dhakal and Maekawa buckling; (d) fatigue with strength degradation and fracture

.. figure:: figures/ReinforcingSteel/buckling_models.svg
   :align: center
   :width: 100%

   Buckling models (L/D is the slenderness ratio): (a) Dhakal and Maekawa in monotonic compression, with points calculated separately from equations (2) and (3) of their paper; (b) Gomes and Appleton after tension to 3 %, effect of :math:`\beta` and :math:`r`

.. figure:: figures/ReinforcingSteel/fatigue_and_fixes.svg
   :align: center
   :width: 100%

   Fatigue and buckling: (a) fatigue in cycles of 3 % strain, with strength degradation (:math:`C_d = 0.389`) and with fracture only (:math:`C_d = 0`); (b) Dhakal and Maekawa buckling: the original version has a jump of 703 MPa at the start of unloading from tension after compression

.. figure:: figures/ReinforcingSteel/white_noise.svg
   :align: center
   :width: 100%

   Increasing cycles (left) and white noise of 200 pulses in 5000 steps (right), after the `OpenSees Digital tests <https://openseesdigital.com/white-noise/uniaxial/>`_: (a, b) strain history; (c, d) Dhakal and Maekawa buckling; (e, f) Gomes and Appleton buckling with isotropic hardening

In these tests, in five cycles at each of several amplitudes from :math:`0.5\,\varepsilon_y` to :math:`1.2\,\varepsilon_{ult}`, and in 30 nested sub-loops, the work done on the material since the start never became negative, and repeated cycles did not generate energy.

Comparison with other steel materials
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The same steel was modeled with other materials of OpenSees, in monotonic loading and in cycles of 0.5 %, 1 %, 2 %, 3 % and 4 % strain that end at zero strain. The columns are the stress in tension at 4 % and 10 % strain, the ratio of the compressive to the tensile stress at 4 %, the largest stress in the cycles, and the dissipated energy. Stresses are in MPa and energy is in MJ/m³.

.. csv-table::
   :header: "Material", "4 %", "10 %", "Ratio", "Cycles", "Energy"
   :widths: 30, 14, 14, 14, 14, 14

   ReinforcingSteel, 576.7, 630.0, 1.094, 635.4, 173.1
   SteelDRC, 576.6, 630.0, 1.094, 623.4, 187.2
   :ref:`Dodd_Restrepo <DoddRestrepo>`, 575.0, 630.0, 1.094, 639.3, 195.0
   :ref:`Steel4 <Steel4>`, 501.3, 622.7, 1.000, 491.8, 132.9
   :ref:`Steel02 <steel02>`, 501.3, 630.0, 1.000, 491.8, 132.6

The materials with bilinear hardening give lower stresses in the cycles and about 23 % less dissipated energy. The input was:

.. code-block:: tcl

   uniaxialMaterial ReinforcingSteel 1 420.0 630.0 200000.0 8000.0 0.01 0.10
   uniaxialMaterial SteelDRC         2 200000.0 420.0 0.10 630.0 0.01 -Psh 3.21
   uniaxialMaterial Dodd_Restrepo    3 420.0 630.0 0.01 0.10 200000.0 0.04 575.0
   uniaxialMaterial Steel4           4 420.0 200000.0 -kin 0.010725 18.0 0.925 0.15 -ult 630.0 20.0
   uniaxialMaterial Steel02          5 420.0 200000.0 0.010725 18.0 0.925 0.15

Comparison with the equations of Dhakal and Maekawa
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Stress in monotonic compression with ``-DMBuck`` and :math:`\alpha = 1.0`. The values calculated separately from equations (2) and (3) of the paper [4]_ are the same to all the digits shown:

.. csv-table::
   :header: ":math:`l_{sr}`", "Stress at -4 % (MPa)", "Stress at -8 % (MPa)"
   :widths: 20, 40, 40

   5, -606.49, -601.59
   8, -494.45, -330.33
   12, -231.30, -91.50
   15, -183.93, -91.50


Convergence and structural verification
---------------------------------------

The first table shows how the consistent tangent affects Newton-Raphson iterations at the fiber-section level. A 500 x 500 mm reinforced concrete section with an axial force of 800 kN and two layers of four 25 mm bars was loaded with cycles of curvature up to 0.00016 1/mm (max 25 iterations per step; non-converged steps in parentheses, counted as 25 iterations each):

.. csv-table::
   :header: "Options", "Original", "Updated", "Change"
   :widths: 49, 18, 18, 15

   no options, 2819 (0), 2819 (0), none
   -GABuck 10 1.0 0.2 0.5, 6147 (25), 3094 (9), -50 %
   -DMBuck 10 1.0, 9054 (267), 3512 (29), -61 %
   -GABuck 10 1.0 0.3 0.5 -CMFatigue 0.35 0.506 0.45, 5097 (12), 3131 (8), -39 %

The updated material was further verified in a controlled four-level OpenSees structural benchmark matrix comparing identical builds that differed only in ``ReinforcingSteel`` across 211 paired ``ReinforcingSteel`` simulations (plus 45 reference-material controls with ``Steel02``, ``Steel4``, and ``SteelDRC``, which matched to 0.0 %) under strict ``Newton`` (``NormDispIncr`` :math:`10^{-8}`, max 30 iterations, up to 4 step halvings, no algorithm switching):

.. csv-table::
   :header: "Benchmark Level (ReinforcingSteel)", "Runs", "Completed (Orig -> Upd)", "Elem Failures", "Mat Failures", "Paired Wall Time"
   :widths: 34, 8, 22, 13, 13, 10

   L1: Fiber sections (``zeroLengthSection``), 38, 23 -> 31, 0 -> 0, 158 -> 60, -17.3 %
   L2: Cyclic RC cantilevers (disc./step/units), 78, 32 -> 73, 362 -> 61, 464 -> 378, -33.9 %
   L3: Cyclic multistory RC frames (2S & 4S), 28, 5 -> 15, 1330 -> 58, 7610 -> 288, -52.0 %
   L4: Dynamic NRHA (11 suites, 2S & 4S), 67, 44 -> 67 (100 %), 149 -> 2, 645 -> 12, -25.1 %
   **All 4 levels combined**, **211**, **104 -> 186 (88.2 %)**, **1841 -> 121 (-93.4 %)**, **8877 -> 738 (-91.7 %)**, **-31.1 %**

On the baseline cyclic RC cantilever (500 x 500 mm, H = 3.5 m, two ``forceBeamColumn`` elements, P-Delta, 19 targets to ±4 % drift), all buckling and combined configurations—including ``-GABuck`` and ``-DMBuck`` combined with ``-CMFatigue`` and ``-IsoHard``—completed 19/19 under strict ``Newton`` (with smooth sequential bar fracture and 0 element compatibility failures for both triple combinations, 0 subdivisions for ``-DMBuck`` + ``-CMFatigue`` + ``-IsoHard``, and a 71x speedup on ``-DMBuck`` + ``-CMFatigue``). Unit-system invariance across ``N-mm``, ``kN-m``, and ``kip-in`` agreed to better than :math:`6 \times 10^{-7}\%` on peak base shear, and 4.74 million internal ``SetMP()`` solver calls across 167 structural analyses converged to dimensionless residuals below :math:`5 \times 10^{-8}`.

The updated material was also validated against published uniaxial and structural benchmarks, including Monti and Nuti [8]_ / Dhakal and Maekawa [4]_ (reproducing Eqs. 2–3 to machine precision, removing a 657 MPa cyclic unloading jump, and eliminating the zero-stress unloading kink), Bae et al. [9]_ (:math:`l_{sr} = 4\text{--}10`), Dodd and Restrepo-Posada [2]_ (exact closure of 16 nested partial loops), Brown and Kunnath [7]_ (constant-amplitude fatigue life and variable-amplitude continuity), Kashani et al. [10]_ (coupled buckling and fatigue), and PEER Lehman and Moehle [11]_ Circular Bridge Column 415 (completing 21/21 drift targets to ±5 % with ``-DMBuck`` at 0 element failures, ``-GABuck``, and combined buckling + fatigue + isotropic hardening).

Solver and discretization advice:

* The slope of the stress-strain curve still changes sharply at the onset of buckling and at :math:`\varepsilon^*` with ``-DMBuck`` (whereas unloading across :math:`\sigma = 0` from compression into tension is now :math:`C^\infty`-smooth). In addition, at severe global P-Delta peak loads (:math:`dV/du = 0`), interior integration points switching between plastic loading and elastic unloading can stall pure ``Newton`` regardless of the steel material (observed identically with ``Steel02``). Using :ref:`NewtonLineSearch <NewtonLineSearch>` or :ref:`SecantNewton <SecantNewton>` (or fallback to :ref:`KrylovNewton <KrylovNewton>`) resolves these limit-point steps cleanly.
* In softening force-based elements (``forceBeamColumn``), overly fine integration meshes where the base integration weight is much smaller than the section depth (e.g., 7 Gauss-Lobatto points on short elements) trigger well-known softening localization [12]_. Regularized plastic-hinge integration such as ``HingeRadau`` (or ``dispBeamColumn``) avoids localization and achieved 100 % completion across all material combinations.


Notes
-----

#. Suggested starting values for the fatigue parameters, from tests on bars with a slenderness ratio of 6 [5]_, are :math:`a = 0.506`, :math:`C_f = 0.26` and :math:`C_d = 0.389`; see also [7]_. The data are limited, and the parameters should be calibrated for bars embedded in concrete. Values from other sources can refer to the strain amplitude, which is half of the range used here, or to full cycles, and must be converted.
#. This material can be computationally expensive, which can affect the performance of large models.
#. With ``-CMFatigue``, envelope reversal origins are tracked independently of the historical peak strain so variable-amplitude reversals from an envelope below the previous extreme are continuous (no stress jump or premature fracture at reversal). Fatigue damage is strictly non-decreasing.
#. The material remembers 28 nested reversals. In deeper sub-loops the two innermost loops are dropped, and the stress is different until the loops are closed. Such deep loops did not occur in 200 random strain histories of 120 half cycles, with amplitudes that first increase and then decrease. The number is set by ``LastRule_RS`` in ``ReinforcingSteel.h``, which must be divisible by 4, and OpenSees must be compiled again after a change.
#. The stress and strain of a bar in a fiber section can be recorded with the response ``stressStrain``, and the work done on the material per unit volume with ``energy``. The damage cannot be recorded.
#. A strain that is not a finite number or is below -0.95 gives an error.
#. ``sendSelf()`` and ``recvSelf()`` serialize a versioned 458-double state vector (``formatVersion = 1``). Parallel (MPI) channels enforce exact size and version matching; ``FileDatastore`` (``database`` / ``restore``) also supports backward-compatible restoration of legacy 207-entry (``LastRule_RS = 20``) databases saved by earlier versions of OpenSees, reconstructing :math:`f_y`, :math:`f_u`, :math:`E_s`, and :math:`\varepsilon_{ult}` from natural coordinates and printing a once-per-process diagnostic for unstored legacy fields (``Energy``, buckling crossing strain, and envelope-reversal origins).
#. The automated test suite in ``tests/test_reinforcing_steel.py`` contains 128 tests covering uniaxial physics, consistent tangents, :math:`C^\infty` ``-DMBuck`` zero-stress unloading continuity, variable-amplitude fatigue continuity, :math:`C^1` fracture smoothing, legacy 207-entry database restoration, cyclic RC cantilevers, a 2-story cyclic RC frame, and nonlinear dynamic response-history analysis.


Changes from earlier versions
-----------------------------

The material was corrected in `pull request 1940 <https://github.com/OpenSees/OpenSees/pull/1940>`_. Results with ``-GABuck``, ``-DMBuck``, ``-CMFatigue`` and ``-IsoHard`` differ from those of earlier versions, those with buckling considerably.

* ``-GABuck``: ``$beta`` is used. It had no effect before.
* **Start of buckling:** the strain at which the stress is zero is recorded at each reversal from tension. Before, two measures of strain were mixed, which gave a jump of the stress in unloading from tension after compression (703 MPa in the figure above) and delayed buckling in monotonic compression.
* ``-DMBuck``: follows equations (2) and (3) of the paper on monotonic compression, while a :math:`C^\infty` one-sided softplus tensile-reference mapping eliminates the zero-stress unloading slope kink without distorting full-tension branches. Jumps at reversals, tensile over-strengthening from the buckling reduction, a strength above that without buckling for small ``$lsr``, and a division by zero are removed.
* **Tangent:** the derivative of the stress for all options. It was wrong with buckling and fatigue, by up to 1887 MPa.
* **Reversal branches:** the result does not depend on the units, and repeated sub-loops return to the branch that they left.
* **Nested sub-loops:** 28 nested reversals are remembered instead of 8. In earlier versions the stress was wrong in deeper loops, which are common when the amplitude decreases slowly.
* **Large steps:** a reversal just after yielding is also recorded if the first step back goes below the yield strain. Before, the bar returned along the envelope.
* **Backbone:** continuous for any length of the yield plateau. A short plateau (``$esh`` up to about 2 ``$fy/$Es``) gave a jump of 28 MPa for :math:`f_y = 420` MPa. Steel without a plateau, with a small ``$Esh``, or with ``$fu`` = ``$fy`` and ``$Esh`` = 0 can be used.
* ``-IsoHard``: the plateau is shortened only when an envelope is left. Before, sub-loops changed it, with jumps of up to 8 MPa, and up to 14 MPa with buckling.
* ``-CMFatigue``: an abandoned iteration cannot break the bar; damage is continuous on sub-loop return to an envelope and on variable-amplitude envelope reversals (via dedicated reversal-origin tracking, removing the former jump of up to 9 MPa); the fracture transition on :math:`D \in [1.0, 1.04]` uses a :math:`C^1`-smooth cubic Hermite ramp to prevent Newton limit cycles during simultaneous bar fracture.
* **State and databases:** complete when a step is repeated, and when the material is copied, reset or saved. The energy includes buckling and fatigue. ``sendSelf()``/``recvSelf()`` include an explicit format version (458 values) and support backward-compatible ``FileDatastore`` restoration of legacy 207-entry databases.
* **Input:** ``$alpha`` of ``-DMBuck`` and the values of ``-IsoHard`` can be omitted, and invalid values are rejected.

**Existing models:**

* Without buckling, fatigue and ``-IsoHard``, and with a clear yield plateau, the results are practically the same if there are no more than 8 nested reversals and the steps are small: the largest difference was 0.1 MPa in 399 of 400 random strain histories with sub-loops. The remaining one had deeper loops.
* With deeper loops the results differ also without any option. In the 200 histories described in `Notes`_, the difference from earlier versions was above 10 MPa in about 10 % of the steps and at most 149 MPa, and the dissipated energy differed by less than 1 %.
* With large steps the difference after a reversal just beyond the yield strain can also be large, 183 MPa in one case with steps of 0.0013.
* With a short plateau the difference is larger, because of the jump in earlier versions.
* A model with this material saved with the ``database`` command (``FileDatastore``) in an earlier version of OpenSees (207-entry format) is automatically recognized and restored with a once-per-process diagnostic for unstored legacy fields (cumulative energy, buckling crossing strain, and envelope-reversal origins). Non-datastore channels (MPI) strictly require matching format versions.


Examples
--------

.. admonition:: Example 1

   ReinforcingSteel in ksi units, then the same with Gomes-Appleton buckling, fatigue and yield plateau reduction.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            uniaxialMaterial ReinforcingSteel 1 60.0 90.0 29000.0 1200.0 0.01 0.12
            uniaxialMaterial ReinforcingSteel 2 60.0 90.0 29000.0 1200.0 0.01 0.12 -GABuck 6.0 1.0 0.4 0.5 -CMFatigue 0.26 0.506 0.389 -IsoHard 4.3 0.01

      .. tab:: Python

         .. code-block:: python

            ops.uniaxialMaterial('ReinforcingSteel', 1, 60.0, 90.0, 29000.0, 1200.0, 0.01, 0.12)
            ops.uniaxialMaterial('ReinforcingSteel', 2, 60.0, 90.0, 29000.0, 1200.0, 0.01, 0.12, '-GABuck', 6.0, 1.0, 0.4, 0.5, '-CMFatigue', 0.26, 0.506, 0.389, '-IsoHard', 4.3, 0.01)

.. admonition:: Example 2

   In MPa: (1) without options; (2) with Dhakal-Maekawa buckling, the default :math:`\alpha = 1.0` and isotropic hardening; (3) with Gomes-Appleton buckling and fatigue; (4) steel without a yield plateau, :math:`\varepsilon_{sh} = f_y/E_s`.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            set fy 420.0; set fu 630.0; set Es 200000.0; set Esh 8000.0; set esh 0.01; set eult 0.10

            uniaxialMaterial ReinforcingSteel 1 $fy $fu $Es $Esh $esh $eult
            uniaxialMaterial ReinforcingSteel 2 $fy $fu $Es $Esh $esh $eult -DMBuck 10.0 -IsoHard 4.3 0.05
            uniaxialMaterial ReinforcingSteel 3 $fy $fu $Es $Esh $esh $eult -GABuck 10.0 1.0 0.3 0.5 -CMFatigue 0.26 0.506 0.389
            uniaxialMaterial ReinforcingSteel 4 500.0 600.0 $Es 5000.0 [expr 500.0/$Es] 0.08

      .. tab:: Python

         .. code-block:: python

            fy, fu, Es, Esh, esh, eult = 420.0, 630.0, 200000.0, 8000.0, 0.01, 0.10

            ops.uniaxialMaterial('ReinforcingSteel', 1, fy, fu, Es, Esh, esh, eult)
            ops.uniaxialMaterial('ReinforcingSteel', 2, fy, fu, Es, Esh, esh, eult, '-DMBuck', 10.0, '-IsoHard', 4.3, 0.05)
            ops.uniaxialMaterial('ReinforcingSteel', 3, fy, fu, Es, Esh, esh, eult, '-GABuck', 10.0, 1.0, 0.3, 0.5, '-CMFatigue', 0.26, 0.506, 0.389)
            ops.uniaxialMaterial('ReinforcingSteel', 4, 500.0, 600.0, Es, 5000.0, 500.0/Es, 0.08)


References
----------

.. [1] Chang, G. and Mander, J. "Seismic Energy Based Fatigue Damage Analysis of Bridge Columns: Part I - Evaluation of Seismic Capacity", NCEER Technical Report 94-0006, 1994.
.. [2] Dodd, L. and Restrepo-Posada, J. "Model for Predicting Cyclic Behavior of Reinforcing Steel", Journal of Structural Engineering, ASCE, 121(3), 433-445, 1995.
.. [3] Gomes, A. and Appleton, J. "Nonlinear Cyclic Stress-Strain Relationship of Reinforcing Bars Including Buckling", Engineering Structures, 19(10), 822-826, 1997.
.. [4] Dhakal, R. and Maekawa, K. "Modeling for Postyield Buckling of Reinforcement", Journal of Structural Engineering, ASCE, 128(9), 1139-1147, 2002.
.. [5] Brown, J. and Kunnath, S.K. "Low Cycle Fatigue Behavior of Longitudinal Reinforcement in Reinforced Concrete Bridge Columns", Technical Report MCEER-00-0007, 2000.
.. [6] Kunnath, S.K., Heo, Y. and Mohle, J.F. "Nonlinear Uniaxial Material Model for Reinforcing Steel Bars", Journal of Structural Engineering, ASCE, 135(4), 335-343, 2009.
.. [7] Brown, J. and Kunnath, S.K. "Low-Cycle Fatigue Failure of Reinforcing Steel Bars", ACI Materials Journal, 101(6), 457-466, 2004.
.. [8] Monti, G. and Nuti, C. "Nonlinear Cyclic Behavior of Reinforcing Bars Including Buckling", Journal of Structural Engineering, ASCE, 118(12), 3268-3284, 1992.
.. [9] Bae, S., Mieses, A.M. and Bayrak, O. "Inelastic Buckling of Reinforcing Bars", Journal of Structural Engineering, ASCE, 131(2), 314-321, 2005.
.. [10] Kashani, M.M., Crewe, A.J. and Alexander, N.A. "Nonlinear Stress-Strain Behaviour of Corrosion-Damaged Reinforcing Bars Including Inelastic Buckling", Engineering Structures, 48, 417-429, 2013.
.. [11] Lehman, D.E. and Moehle, J.P. "Seismic Performance of Well-Confined Concrete Bridge Columns", PEER Report 1998/01, University of California, Berkeley, 2000.
.. [12] Coleman, J. and Spacone, E. "Localization Issues in Force-Based Frame Elements", Journal of Structural Engineering, ASCE, 127(11), 1257-1265, 2001.

Code Developed by: Jon Mohle and Sashi Kunnath, University of California, Davis

Updated by: Marin Grubišić, University of Osijek and GRIT Engineering, Osijek, Croatia
