.. _Concrete04 :

Concrete04 Material -- Popovics Concrete Material
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

This command is used to construct a uniaxial Popovics concrete material object with degraded linear unloading/reloading stiffness according to the work of Karsan-Jirsa and tensile strength with exponential decay. The cyclic unloading and reloading rules of Martinez-Rueda and Elnashai are available as an option via ``-cyclic MartinezRueda``.

.. tabs::

   .. tab:: Tcl

      .. function:: uniaxialMaterial Concrete04 $matTag $fc $ec $ecu $Ec <$fct $et> <$beta> <-cyclic $rule>

   .. tab:: Python

      .. code-block:: python

         ops.uniaxialMaterial('Concrete04', matTag, fc, ec, ecu, Ec, <fct, et>, <beta>, <'-cyclic', rule>)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $matTag, |integer|, integer tag identifying material.
   $fc, |float|, concrete compressive strength at 28 days (compression is negative)*.
   $ec, |float|, concrete strain at maximum strength*.
   $ecu, |float|, concrete strain at crushing strength*.
   $Ec, |float|, initial stiffness**.
   $fct, |float|, maximum tensile strength of concrete (optional; requires ``$et``).
   $et, |float|, ultimate tensile strain of concrete (optional; required if ``$fct`` is given).
   $beta, |float|, exponential curve parameter defining the residual tensile stress (as a factor of ``$fct``) at ``$et`` (optional; default ``0.1``).
   $rule, |string|, "cyclic unloading and reloading rules (optional): ``KarsanJirsa`` (default) or ``MartinezRueda`` (alias ``MartinezRuedaElnashai``). Can follow ``$Ec``, ``$et``, or ``$beta``."

.. note::
  * Compressive concrete parameters should be input as negative values (if input as positive, they will be converted to negative internally).
  * The envelope of the compressive stress-strain response is defined using the model proposed by [#Popovic1973]_. If the user defines :math:`E_c = 57000\sqrt{|f'_{cc}|}` (in psi units) then the envelope curve is identical to that proposed by [#Mander1988]_.
  * Model Characteristic (default ``KarsanJirsa`` rules): For loading in compression, the envelope to the stress-strain curve follows the model proposed by Popovics (1973) until the concrete crushing strain ``$ecu`` is reached, beyond which the compressive stress is zero. For unloading and reloading in compression, the [#Karsan1969]_ model is used to determine the linear slope of the curve; unloading and reloading follow the same straight line. For tensile loading, an exponential curve is used to define the envelope, and secant stiffness is used for tensile unloading and reloading.


.. figure:: figures/Concrete04/Concrete04A.png
  :align: center
  :figclass: align-center


.. figure:: figures/Concrete04/Concrete04B.png
  :align: center
  :figclass: align-center


Cyclic Rules of Martinez-Rueda and Elnashai
"""""""""""""""""""""""""""""""""""""""""""

With the default ``KarsanJirsa`` rules, ``Concrete04`` unloads and reloads in compression along the same degraded straight line, so repeated compressive cycles dissipate no hysteretic energy. Specifying ``-cyclic MartinezRueda`` retains the identical Popovics monotonic compressive envelope while replacing the compressive and tensile cyclic rules with the formulation of Martinez-Rueda and Elnashai [#MartinezRueda1997]_. Without this option, the stress and tangent stiffness of the material are unchanged.

.. tabs::

   .. tab:: Tcl

      .. code-block:: tcl

         # Confined concrete (MPa), gradual tension softening (recommended with tension)
         uniaxialMaterial Concrete04 1 -39.0 -0.005 -0.04 27386.0 2.2 0.001 0.1 -cyclic MartinezRueda

         # Confined concrete (MPa), sudden drop at cracking as in the paper (et = 0)
         uniaxialMaterial Concrete04 2 -39.0 -0.005 -0.04 27386.0 2.2 0.0 0.1 -cyclic MartinezRueda

         # Unconfined concrete (MPa), compression only (-cyclic directly after Ec)
         uniaxialMaterial Concrete04 3 -30.0 -0.002 -0.01 27386.0 -cyclic MartinezRueda

   .. tab:: Python

      .. code-block:: python

         # Confined concrete (MPa), gradual tension softening (recommended with tension)
         ops.uniaxialMaterial('Concrete04', 1, -39.0, -0.005, -0.04, 27386.0, 2.2, 0.001, 0.1, '-cyclic', 'MartinezRueda')

         # Confined concrete (MPa), sudden drop at cracking as in the paper (et = 0)
         ops.uniaxialMaterial('Concrete04', 2, -39.0, -0.005, -0.04, 27386.0, 2.2, 0.0, 0.1, '-cyclic', 'MartinezRueda')

         # Unconfined concrete (MPa), compression only ('-cyclic' directly after Ec)
         ops.uniaxialMaterial('Concrete04', 3, -30.0, -0.002, -0.01, 27386.0, '-cyclic', 'MartinezRueda')

.. figure:: figures/Concrete04/cyclic_response.svg
  :align: center
  :width: 98%
  :figclass: align-center
  :alt: Comparison of default Karsan-Jirsa and Martinez-Rueda cyclic responses for unconfined and confined concrete

  Comparison of the default ``KarsanJirsa`` rules and ``-cyclic MartinezRueda`` under the same compressive strain history (without tension): (a) unconfined concrete (:math:`E_c = 27.39\ \mathrm{GPa}`); (b) confined concrete (:math:`E_c = 27.39\ \mathrm{GPa}`). Shaded loops illustrate the hysteretic energy dissipated by ``MartinezRueda`` versus zero loop area for ``KarsanJirsa``.

Constitutive Formulation
~~~~~~~~~~~~~~~~~~~~~~~~

In the equations below, compressive stresses and strains are written as positive magnitudes (:math:`f'_c = |f_c|`, :math:`\varepsilon_c = |e_c|`, :math:`\varepsilon_{cu} = |e_{cu}|`), matching [#MartinezRueda1997]_; OpenSees input and output follow the standard sign convention (compression negative, tension positive).

**1. Monotonic Compressive Envelope and Crushing**

Monotonic loading follows the Popovics [#Popovic1973]_ curve up to :math:`\varepsilon_{cu}`:

.. math::

   f_{\mathrm{env}}(\varepsilon) = f'_c \frac{x\,r}{r - 1 + x^r}, \qquad x = \frac{\varepsilon}{\varepsilon_c}, \qquad r = \frac{E_c}{E_c - f'_c/\varepsilon_c}

Once :math:`\varepsilon > \varepsilon_{cu}`, crushing is permanent (:math:`f_c = 0`, :math:`E_t = 0` for all subsequent compressive and tensile steps). Use a large ``$ecu`` when crushing should not occur (for example, to compare with formulations without a crushing cutoff).

**2. Inelastic Strain in Three Strain Ranges**

The zero-stress inelastic strain :math:`\varepsilon_{pl}` is updated whenever a new maximum compressive strain :math:`\varepsilon_{un}` is reached (either on the envelope or on the returning branch), always using the envelope stress :math:`f_{un} = f_{\mathrm{env}}(\varepsilon_{un})`:

.. math::

   \varepsilon_{pl} =
   \begin{cases}
   \varepsilon_{un} - \dfrac{f_{un}}{E_c}, & 0 \le \varepsilon_{un} \le \varepsilon_{35} \\[8pt]
   \max\!\left(\varepsilon_{pl,35},\; \varepsilon_{un} - \dfrac{(\varepsilon_{un} + \varepsilon_a)\,f_{un}}{f_{un} + E_c\,\varepsilon_a}\right), & \varepsilon_{35} < \varepsilon_{un} \le 2.5\,\varepsilon_c \\[10pt]
   \dfrac{|f_f|\,\varepsilon_{un} - |\varepsilon_f|\,f_{un}}{|f_f| + f_{un}}, & \varepsilon_{un} > 2.5\,\varepsilon_c
   \end{cases}

where:

* :math:`\varepsilon_{35}` is the strain on the ascending branch where :math:`f_{\mathrm{env}}(\varepsilon_{35}) = 0.35\,f'_c`, and :math:`\varepsilon_{pl,35} = \varepsilon_{35} - 0.35\,f'_c/E_c`;
* in the intermediate range, :math:`\varepsilon_a = a\sqrt{\varepsilon_{un}\varepsilon_c}` with :math:`a = \max\!\big(\varepsilon_c/(\varepsilon_c + \varepsilon_{un}),\; 0.09\,\varepsilon_{un}/\varepsilon_c\big)` (Mander et al. [#Mander1988]_);
* in the high-strain range, the focal point :math:`(\varepsilon_f, f_f)` is adapted from Yankelevsky and Reinhardt [#Yankelevsky1987]_ and anchored at :math:`\varepsilon_{cr} = 2.5\,\varepsilon_c` for continuity:

.. math::

   |\varepsilon_f| = \frac{f_{cr}\,\varepsilon_{pl,cr}}{E_c\,(\varepsilon_{cr} - \varepsilon_{pl,cr}) - f_{cr}} = \varepsilon_{pl,cr}\frac{f_{cr} + E_c\,\varepsilon_{a,cr}}{E_c\,\varepsilon_{cr} - f_{cr}}, \qquad |f_f| = E_c\,|\varepsilon_f|

where the second form cancels :math:`f_{cr}` algebraically to avoid :math:`0/0` on steep descending envelopes.

**3. Compressive Unloading**

Unloading from any reversal point :math:`(\varepsilon_0, f_0)` (on the envelope, a reloading branch, or a returning branch) follows a second-degree parabola to :math:`(\varepsilon_{pl}, 0)` with zero tangent slope at :math:`\varepsilon_{pl}`:

.. math::

   f_c(\varepsilon) = f_0 \left(\frac{\varepsilon - \varepsilon_{pl}}{\varepsilon_0 - \varepsilon_{pl}}\right)^2, \qquad E_t(\varepsilon) = \frac{2\,f_0\,(\varepsilon - \varepsilon_{pl})}{(\varepsilon_0 - \varepsilon_{pl})^2}

At small compressive strains the initial unloading tangent :math:`2 f_0 / (\varepsilon_0 - \varepsilon_{pl})` can reach up to :math:`2 E_c`.

**4. Compressive Reloading, Return to Envelope, and Partial Unloading**

Reloading from :math:`(\varepsilon_{ro}, f_{ro})` (either on an unloading parabola or from :math:`(\varepsilon_{pl}, 0)` after tension) is bilinear:

1. **Reloading branch** (:math:`\varepsilon_{ro} \le \varepsilon \le \varepsilon_{un}`): a straight line from :math:`(\varepsilon_{ro}, f_{ro})` to the degraded common point :math:`(\varepsilon_{un}, f_{new})`.
2. **Returning branch** (:math:`\varepsilon_{un} < \varepsilon < \varepsilon_{re}`): a straight line from :math:`(\varepsilon_{un}, f_{new})` back to :math:`(\varepsilon_{re}, f_{\mathrm{env}}(\varepsilon_{re}))`, capped so it never exceeds :math:`f_{\mathrm{env}}(\varepsilon)` on steep envelopes.

For complete unloading (:math:`\varepsilon_{ro} = \varepsilon_{pl}`), the degraded stress :math:`f_{cp}` lies on the scaled Popovics common-point curve (:math:`0.9\,f'_c`, :math:`0.9\,\varepsilon_c`) and the full returning strain is the average of :math:`\varepsilon_{un}` and the Karsan-Jirsa returning strain:

.. math::

   f_{cp} = 0.9\,f'_c \frac{x_2\,r}{r - 1 + x_2^r} \quad \left(x_2 = \frac{\varepsilon_{un}}{0.9\,\varepsilon_c}\right), \qquad \varepsilon_{ret} = \frac{1}{2}\!\left[\varepsilon_{un} + \left(0.00273 + 1.2651\,\frac{\varepsilon_{un}}{\varepsilon_c}\right)\varepsilon_c\right]

To keep reloading stiffness strictly positive after partial unloading, both the cyclic strength loss and the return distance are scaled by the quadratic unloading depth :math:`d`:

.. math::

   d = \left(\frac{\varepsilon_{un} - \varepsilon_{ro}}{\varepsilon_{un} - \varepsilon_{pl}}\right)^2

.. math::

   f_{new} = \min\!\big(f_{new,\mathrm{prev}},\; f_{un} - (f_{un} - f_{cp})\,d\big)

.. math::

   \varepsilon_{re} = \max\!\big(\varepsilon_{re,\mathrm{prev}},\; \varepsilon_{un} + (\varepsilon_{ret} - \varepsilon_{un})\,d\big)

For complete unloading (:math:`\varepsilon_{ro} = \varepsilon_{pl}`), :math:`d = 1` and the rule reduces identically to equations (36)–(43) of [#MartinezRueda1997]_.

.. figure:: figures/Concrete04/cyclic_rules.svg
  :align: center
  :width: 98%
  :figclass: align-center
  :alt: Key points of complete unloading/reloading and depth scaling for partial unloading

  Anatomy of the cyclic rules (unconfined concrete, unloading from :math:`\varepsilon_{un} = -4\text{‰}`): (a) complete unloading along the parabola to :math:`(\varepsilon_{pl}, 0)`, linear reloading to :math:`(\varepsilon_{un}, f_{new})` on the :math:`0.9\,f'_c, 0.9\,\varepsilon_c` common-point curve, and linear return to :math:`(\varepsilon_{re}, f_{re})`; (b) partial unloading by 12% and 50%, showing how quadratic depth scaling keeps reloading stiffness positive where the unmodified literal rule gives a negative slope.

.. figure:: figures/Concrete04/cyclic_inelastic_stiffness.svg
  :align: center
  :width: 100%
  :figclass: align-center
  :alt: Three-range inelastic strain, secant stiffness degradation, and hysteretic energy per cycle

  Cyclic degradation characteristics: (a) inelastic strain :math:`\varepsilon_{pl}` across the low, intermediate, and high-strain ranges, with inset showing removal of the paper's small downward jump at :math:`\varepsilon_{35}`; (b) monotonic degradation of unloading (:math:`E_{su}/E_c`) and reloading (:math:`E_{src}/E_c`) secant stiffnesses up to :math:`10\,\varepsilon_c`, avoiding the high-strain rebound of Mander (1988); (c) hysteretic energy dissipated per stabilized full cycle, :math:`W_{\mathrm{loop}} = \tfrac{1}{6}\,f_{new}(\varepsilon_{un}-\varepsilon_{pl})`, compared with zero dissipation under ``KarsanJirsa``.

**5. Tensile Behavior and Post-Compression Degradation**

Tension begins at the current inelastic strain :math:`\varepsilon_{pl}` rather than at zero strain, with tensile strain measured as :math:`w = \varepsilon_{pl} - \varepsilon_{\mathrm{comp}} \ge 0`. Prior compressive damage reduces both the tensile strength and elastic tensile modulus by the factor :math:`(1 - \varepsilon_{pl}/\varepsilon_c)`:

.. math::

   f_{t,\mathrm{red}} = f_{ct}\max\!\left(0,\; 1 - \frac{\varepsilon_{pl}}{\varepsilon_c}\right), \qquad E_{t,\mathrm{red}} = E_c\max\!\left(0,\; 1 - \frac{\varepsilon_{pl}}{\varepsilon_c}\right)

Thus tensile resistance vanishes completely once :math:`\varepsilon_{pl} \ge \varepsilon_c`. The post-cracking behavior depends on ``$et``:

* **Brittle cracking** (``$et <= $fct/$Ec``, e.g. ``$et = 0``): the tensile stress drops abruptly to zero when :math:`w > f_{ct}/E_c`, matching [#MartinezRueda1997]_.
* **Exponential softening** (``$et > $fct/$Ec``): for :math:`f_{ct}/E_c < w \le e_t`, the tensile envelope decays exponentially as :math:`f_{t,\mathrm{red}}\,\beta^{(w - f_{ct}/E_c)/(e_t - f_{ct}/E_c)}` with secant unloading/reloading back to :math:`(\varepsilon_{pl}, 0)`.

In both modes a crack is permanent, while the compressive response is not affected by previous cracking.

With tension, use gradual softening in the verified stability window ``$et = 0.001`` to ``0.002`` with ``$beta = 0.05`` to ``0.15`` (default ``0.1``), which keeps the initial post-cracking negative tangent moderate (:math:`|E_{t,\mathrm{soft}}| = |f_{ct}\ln\beta/(e_t - f_{ct}/E_c)| \le 10\ \mathrm{GPa}`) and the cutoff stress jump small (:math:`\beta f_{ct} \le 0.45\ \mathrm{MPa}`). Avoid three regimes that degrade Newton--Raphson convergence in force-based fiber elements: (i) brittle cracking (``$et = 0``) on lightly reinforced members (:math:`\rho < 0.3\%`), where the full :math:`f_{ct} \to 0` drop can stall dynamic steps; (ii) overly steep post-cracking softening (e.g., ``$et <= 0.0005`` or ``$beta <= 0.01`` at ``$et = 0.001``, giving :math:`|E_{t,\mathrm{soft}}| > 15\ \mathrm{GPa}`), which can trigger section-level negative-stiffness snap-back inside ``forceBeamColumn``; and (iii) large residual-stress jumps (``$beta >= 0.30``), which increase step subdivisions. In earthquake analyses of lightly reinforced cantilever columns with one ``forceBeamColumn`` element (``$fct`` = 2.2 MPa), where other algorithms and smaller steps were tried after ``Newton`` failed, 16 of 36 analyses stopped with ``$et = 0``, 2 of 36 with ``$et = 0.0005``, and none with ``$et = 0.001`` or ``0.002``. Across a broader four-level structural verification suite (fiber sections, regular and lightly reinforced cantilevers, 2- and 4-story cyclic frames, and 15 nonlinear dynamic NRHA suites), ``$et = 0.001, $beta = 0.1`` achieved the highest strict pure-Newton completion rate of all tested tension and reference concrete configurations. If pure ``Newton`` stalls at a global P-:math:`\Delta` limit point or steep softening transition, escalating that step to ``NewtonLineSearch``, ``KrylovNewton``, or ``SecantNewton`` (or using regularized ``HingeRadau`` plastic-hinge integration) resolves convergence cleanly. These results depend on structural layout and reinforcement ratio, so verify convergence on your own model.

.. figure:: figures/Concrete04/cyclic_tension.svg
  :align: center
  :width: 98%
  :figclass: align-center
  :alt: Tensile response with brittle drop or exponential softening, and tension after compression

  Tensile behavior of confined concrete (:math:`f_{ct} = 2.2\ \mathrm{MPa}`): (a) virgin tension comparing brittle cracking (:math:`e_t \le f_{ct}/E_c`) and exponential softening (:math:`e_t = 0.001`, :math:`\beta = 0.1`) with secant unloading/reloading; (b) tension after unloading from :math:`0.3\,\varepsilon_{cc}`, :math:`0.8\,\varepsilon_{cc}`, and :math:`1.5\,\varepsilon_{cc}` (:math:`e_t = 0`), illustrating tensile onset at :math:`\varepsilon_{pl}` and progressive loss of tensile strength.

Implementation Details, Paper Corrections, and Limitations
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The implementation corrects four typographical errors in [#MartinezRueda1997]_ and adds safeguards that keep the response stable, listed in the note below:

.. list-table:: Corrections to misprints in Martinez-Rueda and Elnashai (1997)
   :header-rows: 1
   :widths: 12 42 46

   * - Equation
     - Printed in paper
     - Implemented correction
   * - Eq. (30)
     - Missing factor :math:`f_{un}` in numerator of Mander :math:`\varepsilon_{pl}`
     - :math:`\varepsilon_{pl} = \varepsilon_{un} - \dfrac{(\varepsilon_{un}+\varepsilon_a)f_{un}}{f_{un}+E_c\varepsilon_a}` (matching Eq. (8))
   * - Eq. (31)
     - :math:`(f_{cr}\varepsilon_{un} - |\varepsilon_f|)/(f_{cr} + f_{un})`
     - :math:`(|f_f|\varepsilon_{un} - |\varepsilon_f|f_{un})/(|f_f| + f_{un})` (line through focal point :math:`(\varepsilon_f, f_f)`)
   * - Eq. (32)
     - Denominator written with :math:`E_c(\varepsilon_{cr}\varepsilon_{pl,cr}) - f_{cr}`
     - :math:`E_c(\varepsilon_{cr} - \varepsilon_{pl,cr}) - f_{cr}` (dimensionally consistent)
   * - Eq. (41)
     - :math:`\varepsilon'_{re} = S_r\,\varepsilon_{un}`
     - :math:`\varepsilon'_{re} = S_r\,\varepsilon_c` (:math:`S_r` is a ratio to :math:`\varepsilon_c`)

.. note::
  * **Input validation and trial-strain safety** with ``-cyclic MartinezRueda``: all numeric arguments must be finite (no ``NaN`` or ``Inf``); ``$fc``, ``$ec``, and ``$ecu`` must be non-zero with :math:`|e_{cu}| \ge |e_c|`; :math:`E_c > |f_c/e_c|` (strictly :math:`E_c|e_c| > (1 + 10^{-6})|f_c|`); ``$fct >= 0``; and ``0 < $beta <= 1`` when softening is active (``$fct > 0`` and ``$et > $fct/$Ec``). Specifying ``$fct`` without ``$et`` or passing unknown trailing arguments produces an error for both rules. In addition, non-finite trial strains (``NaN`` or ``Inf``) passed to ``setTrialStrain()`` are rejected cleanly (reverting to the last committed state and returning ``-1``) for both cyclic rules.
  * **Steep descending envelopes:** when :math:`E_c` is very close to :math:`|f_c/e_c|` (e.g., high-strength concrete with :math:`E_c/|f_c/e_c| < 1.05`, :math:`r > 20`), the Popovics post-peak branch drops steeply, and the paper's common-point stress :math:`f_{new}` drops sharply. After one complete unloading from the peak :math:`\varepsilon_c`, the first reloading reaches :math:`0.90\,f'_c` for :math:`E_c = 2.0\,|f_c/e_c|` (:math:`r = 2`), :math:`0.84\,f'_c` for :math:`E_c = 1.11\,|f_c/e_c|` (:math:`r \approx 10`), :math:`0.22\,f'_c` for :math:`E_c = 1.021\,|f_c/e_c|` (:math:`r = 49`), and :math:`0.19\,f'_c` for :math:`E_c = 1.02\,|f_c/e_c|` (:math:`r = 51`). Because the unloading parabola returns :math:`\tfrac{1}{3}f_{un}(\varepsilon_{un}-\varepsilon_{pl})` while linear reloading requires :math:`\tfrac{1}{2}f_{new}(\varepsilon_{un}-\varepsilon_{pl})`, the single-loop work of this first degrading cycle becomes negative whenever :math:`f_{new} < \tfrac{2}{3}f_{un}`. The total work since the virgin state remains positive, and all subsequent closed cycles stabilize with positive dissipated energy :math:`\tfrac{1}{6}f_{new}(\varepsilon_{un}-\varepsilon_{pl}) > 0`. In structural analyses with very steep envelopes (:math:`r > 20`), pair the material with ``NewtonLineSearch`` or ``HingeRadau`` integration to handle rapid post-peak softening.
  * **Stability safeguards:** (i) quadratic depth scaling for partial unloading; (ii) :math:`\varepsilon_{pl}` is non-decreasing across :math:`\varepsilon_{35}` and is always evaluated from the envelope stress; (iii) the returning line is capped by the Popovics envelope; (iv) the tangent is the exact derivative of the stress on every branch. These safeguards do not guarantee that an analysis converges.
  * **Saved models:** ``$et``, ``$beta`` and the state of the cyclic rules are now saved with the model. ``Concrete04`` in a database of an older OpenSees version can be restored if it has no tension (``$fct = 0``); it continues with the default ``KarsanJirsa`` rules, and the message ``FileDatastore::recvVector() - failed`` can be ignored for it. With tension, ``restore`` stops with an error, because older versions did not save ``$et`` and ``$beta``. This applies only to ``Concrete04``: the format of other objects in the database, such as load patterns, can also differ between versions.
  * **Validation scope:** the implementation is verified against an independent Python reference of the equations, the stiffness degradation curves in Figs. 4 and 5 of [#MartinezRueda1997]_, a comparison with SeismoStruct's ``con_ma`` material (see below), white-noise and random-loop tests, the work of cycles with and without exponential tension softening, and a four-level structural verification matrix (fiber sections, regular and lightly reinforced cantilevers, 2- and 4-story cyclic frames, 15 nonlinear dynamic NRHA suites, unit-system invariance across ``N-mm``/``kN-m``/``kip-in`` to :math:`< 5.5\times 10^{-8}\%`, and PEER Lehman & Moehle Circular RC Column 415 up to :math:`\pm 5\%` drift including coupled ``ReinforcingSteel``). However, the quadratic partial-unloading scaling factor has not been calibrated against laboratory tests, and direct comparisons against experimental uniaxial cyclic concrete stress-strain records have not yet been performed.

Comparison with SeismoStruct (``con_ma``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The ``con_ma`` material of SeismoStruct (version 2027) is based on the same rules of Martinez-Rueda and Elnashai [#MartinezRueda1997]_, with three differences that are described below. The figure below compares ``Concrete04 -cyclic MartinezRueda`` against SeismoStruct ``con_ma`` over a 1500-step multi-reversal cyclic history (including full unloading, partial unloading, tension after compression, and strains up to :math:`4.5\,\varepsilon_c` for the unconfined and :math:`2.2\,\varepsilon_c` for the confined concrete) for two concrete definitions (:math:`E_c = 24.87\ \mathrm{GPa}`, :math:`f_{ct} = 2.2\ \mathrm{MPa}`, :math:`e_t = 0`, no crushing cutoff):

* **Unconfined** (:math:`k = 1.0`): :math:`f'_c = -28.0\ \mathrm{MPa}`, :math:`\varepsilon_c = -0.002` — overall RMS difference :math:`0.33\ \mathrm{MPa}` (:math:`1.2\%\,f'_c`).
* **Confined** (:math:`k = 1.2`): :math:`f'_{cc} = -33.6\ \mathrm{MPa}`, :math:`\varepsilon_{cc} = -0.004` — overall RMS difference :math:`0.41\ \mathrm{MPa}` (:math:`1.2\%\,f'_{cc}`).

.. figure:: figures/Concrete04/cyclic_seismostruct.svg
  :align: center
  :width: 98%
  :figclass: align-center
  :alt: Point-by-point stress-strain and residual comparison of OpenSees Concrete04 -cyclic MartinezRueda and SeismoStruct con_ma

  Point-by-point comparison of OpenSees ``Concrete04 -cyclic MartinezRueda`` and SeismoStruct ``con_ma`` (top) with step-by-step stress residuals :math:`\sigma_{\mathrm{OPS}} - \sigma_{\mathrm{SS}}` (bottom): (a) unconfined concrete (:math:`k = 1.0`); (b) confined concrete (:math:`k = 1.2`).

The envelope, the unloading parabolas, the tensile stiffness before cracking, and the reloading lines after complete unloading agree to within 0.006 MPa (0.02 % of :math:`f'_c`). The unloading parabolas cover the intermediate range of :math:`\varepsilon_{pl}` for both concretes and the high range (:math:`\varepsilon_{un} > 2.5\,\varepsilon_c`) for the unconfined concrete. The low range (:math:`\varepsilon_{un} \le \varepsilon_{35}`) was not tested. There are three differences:

1. **Partial unloading:** OpenSees scales the loss of strength by :math:`d = \big((\varepsilon_{un}-\varepsilon_{ro})/(\varepsilon_{un}-\varepsilon_{pl})\big)^2`, SeismoStruct by the ratio of stresses :math:`d_{\sigma} = (f_{un}-f_{ro})/f_{un}`. Both are 1 after complete unloading, and both keep the reloading stiffness positive. The factor :math:`d` is kept in OpenSees because the tangent then does not jump at a very small reversal, and the first loop does not generate energy if :math:`f_{cp} > \tfrac{2}{3}f_{un}`. With :math:`d_{\sigma}` the work of the first loop is negative after a small unloading.
2. **Return to the envelope:** OpenSees follows Eq. (40) of the paper, the average of :math:`\varepsilon_{un}` and the Karsan-Jirsa strain :math:`\varepsilon'_{re} = (0.00273 + 1.2651\,\varepsilon_{un}/\varepsilon_c)\,\varepsilon_c`. The SeismoStruct results agree with

   .. math::

      \varepsilon_{re} = \frac{1}{2}\Big[\varepsilon_{un} + \big(\varepsilon'_{re} - \varepsilon_{un}\big)\,d_{\sigma} + \varepsilon_{int}\Big]

   where :math:`\varepsilon_{int}` is the strain at which the extended reloading line meets the envelope.
3. **After cracking:** with ``$et = 0`` the stress in OpenSees drops to zero, as in the paper. In SeismoStruct it decreases linearly to zero over a strain of about :math:`2\times10^{-5}` in both examples, which have the same :math:`f_{ct}` and :math:`E_c`.

With these three rules of SeismoStruct in the Python model of the equations, the RMS difference decreases to about 0.001 MPa for both concretes, so they explain all visible differences. The rules of SeismoStruct were derived from its results, not from its source code. The strain history and the results of SeismoStruct are in the OpenSees repository (``tests/concrete04_seismostruct.csv``) and are part of its tests.

Verification Under Increasing-Amplitude and White-Noise Histories
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The cyclic formulation has been verified under the strain histories of the `OpenSees Digital uniaxial white-noise tests <https://openseesdigital.com/white-noise/uniaxial/>`_ by |mhscott| (increasing-amplitude cycles and 200-pulse Gaussian white noise with trapezoidal modulation, plus ``reset``, abandoned trial steps via ``revertToLastCommit``, and ``save``/``restore`` across process boundaries).

The figure below shows these histories for the two concretes of the comparison with SeismoStruct: :math:`E_c = 24.87\ \mathrm{GPa}`, :math:`f_{ct} = 2.2\ \mathrm{MPa}`, :math:`e_t = 0`, and no crushing cutoff. The largest strain is :math:`3\,\varepsilon_c`. For the unconfined concrete this is 0.006, the same as in the OpenSees Digital tests. Most of the positive strain range is not shown, because the stress there is zero after cracking. For both concretes and 50 white-noise histories, the stress agrees with the independent Python reference to round-off.

.. figure:: figures/Concrete04/cyclic_white_noise.svg
  :align: center
  :width: 98%
  :figclass: align-center
  :alt: Strain histories with increasing amplitudes and white noise, and the stress-strain response of unconfined and confined concrete in MPa

  Strain histories relative to the strain at peak stress of each concrete: (a) increasing-amplitude cycles and (b) white noise (``seed = 298650``). Response of (c, d) unconfined concrete (:math:`f'_c = -28\ \mathrm{MPa}`, :math:`\varepsilon_c = -0.002`) and (e, f) confined concrete (:math:`f'_{cc} = -33.6\ \mathrm{MPa}`, :math:`\varepsilon_{cc} = -0.004`) with the default and the new rules.

Code Developed by: Laura Lowes, University of Washington and Michael Berry, University of Washington. Cyclic rules of Martinez-Rueda and Elnashai added by Marin Grubišić.

Images Developed by |silvia| (``Concrete04A``, ``Concrete04B``) and Marin Grubišić (cyclic figures).

.. [#Mander1988]  Mander, J. B., Priestley, M. J. N., and Park, R. (1988). "Theoretical stress-strain model for confined concrete." *Journal of Structural Engineering*, ASCE, 114(8), 1804-1825.
.. [#Popovic1973] Popovics, S. (1973). "A numerical approach to the complete stress strain curve for concrete." *Cement and Concrete Research*, 3(5), 583-599.
.. [#Karsan1969]  Karsan, I. D., and Jirsa, J. O. (1969). "Behavior of concrete under compressive loading." *Journal of the Structural Division*, ASCE, 95(ST12), 2543-2563.
.. [#MartinezRueda1997] Martinez-Rueda, J. E., and Elnashai, A. S. (1997). "Confined concrete model under cyclic load." *Materials and Structures*, 30(3), 139-147.
.. [#Yankelevsky1987] Yankelevsky, D. Z., and Reinhardt, H. W. (1987). "Model for cyclic compressive behavior of concrete." *Journal of Structural Engineering*, ASCE, 113(2), 228-239.
