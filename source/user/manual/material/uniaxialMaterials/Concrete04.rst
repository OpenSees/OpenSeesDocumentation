.. _Concrete04 :

Concrete04 Material -- Popovics Concrete Material
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

This command is used to construct a uniaxial Popovics concrete material object with degraded linear unloading/reloading stiffness according to the work of Karsan-Jirsa and tensile strength with exponential decay. The unloading and reloading rules of Martinez-Rueda and Elnashai are available as an option.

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
   $fc, |float|,  concrete compressive strength at 28 days (compression is negative)*.
   $ec, |float|, concrete strain at maximum strength*.
   $ecu, |float|, concrete crushing strength*.
   $Ec, |float|, initial stifness**.
   $fct, |float|, maximum tensile strength of concrete.
   $et, |float|, ultimate tensile strain of concrete.
   $beta, |float|, exponential curve parameter to define the residual stress (as a factor of $fct) at $et (default 0.1).
   $rule, |string|, unloading and reloading rules: ``KarsanJirsa`` (default) or ``MartinezRueda`` (see below).

.. note::
  * Compressive concrete parameters should be input as negative values (if input as positive, they will be converted to negative internally).
  * The envelope of the compressive stress-strain response is defined using the model proposed by [#Popovic1973]_. If the user defines :math:`E_c = 57000 \sqrt(f_{cc})` (in psi unit) then the envelope curve is identical to proposed by [#Mander1988]_.
  * Model Characteristic: For loading in compression, the envelope to the stress-strain curve follows the model proposed by Popovics (1973) until the concrete crushing strength is achieved and also for strains beyond that corresponding to the crushing strength. For unloading and reloading in compression, the [#Karsan1969]_ is used to determine the slope of the curve. For tensile loading, an exponential curve is used to define the envelope to the stress-strain curve. For unloading and reloading in tensile, the secant stiffness is used to define the path.


.. figure:: figures/Concrete04/Concrete04A.png
  :align: center
  :figclass: align-center


.. figure:: figures/Concrete04/Concrete04B.png
  :align: center
  :figclass: align-center

Cyclic rules of Martinez-Rueda and Elnashai
"""""""""""""""""""""""""""""""""""""""""""

With ``-cyclic MartinezRueda`` the material follows the unloading and reloading rules of Martinez-Rueda and Elnashai [#MartinezRueda1997]_ in compression and in tension. The envelope in compression is the same. Without the option the response of the material does not change.

.. tabs::

   .. tab:: Tcl

      .. code-block:: tcl

         # confined concrete (MPa), tension drops to zero after cracking (et = 0)
         uniaxialMaterial Concrete04 1 -39.0 -0.005 -0.04 27386.0 2.2 0.0 0.1 -cyclic MartinezRueda

   .. tab:: Python

      .. code-block:: python

         # confined concrete (MPa), tension drops to zero after cracking (et = 0)
         ops.uniaxialMaterial('Concrete04', 1, -39.0, -0.005, -0.04, 27386.0, 2.2, 0.0, 0.1, '-cyclic', 'MartinezRueda')

.. figure:: figures/Concrete04/cyclic_response.svg
  :align: center
  :width: 95%
  :figclass: align-center

  Default rules and rules of Martinez-Rueda and Elnashai for the same strain history, without tension: (a) unconfined concrete; (b) confined concrete.

* **Envelope:** the stress is zero, permanently, after $ecu. Use a large $ecu if the concrete must not crush.
* **Unloading:** a parabola from the point of reversal to zero stress at the inelastic strain :math:`\varepsilon_{pl}`, where its slope is zero. At small strains the initial slope of the parabola is up to :math:`2E_c`.
* **Reloading:** a line to the reduced stress :math:`f_{new}` at the largest previous strain :math:`\varepsilon_{un}`, then a line that returns to the envelope at :math:`\varepsilon_{re}`.
* **Tension:** starts at :math:`\varepsilon_{pl}`, not at zero strain, with the strength :math:`f_{ct}(1-\varepsilon_{pl}/\varepsilon_c)`, and vanishes for :math:`\varepsilon_{pl} \ge \varepsilon_c`. A crack is permanent. If $et is not larger than $fct/$Ec, for example 0, the stress drops to zero at cracking, as in the paper. Otherwise it follows the exponential softening with $et and $beta, measured from :math:`\varepsilon_{pl}`.

.. figure:: figures/Concrete04/cyclic_rules.svg
  :align: center
  :width: 95%
  :figclass: align-center

  Points of the rules: (a) complete unloading and reloading; (b) reloading from :math:`\varepsilon_{ro}` after a partial unloading.

.. figure:: figures/Concrete04/cyclic_tension.svg
  :align: center
  :width: 95%
  :figclass: align-center

  Confined concrete in tension, $fct = 2.2 MPa: (a) sudden drop and softening; (b) tension after compression.

.. note::
  * $Ec must be larger than $fc/$ec, and all values must be finite.
  * If $Ec is close to $fc/$ec, the envelope is steep after the peak and :math:`f_{new}` of the paper is small. After complete unloading from the peak, the first reloading reaches 0.90 $fc for $Ec = 2 $fc/$ec, 0.84 $fc for $Ec = 1.11 $fc/$ec, but only 0.19 $fc for $Ec = 1.02 $fc/$ec. The loss is larger at strains beyond the peak.
  * Misprints in equations (30), (31), (32) and (41) of the paper are corrected.
  * After a partial unloading, the loss of strength and the distance :math:`\varepsilon_{re}-\varepsilon_{un}` are multiplied by :math:`((\varepsilon_{un}-\varepsilon_{ro})/(\varepsilon_{un}-\varepsilon_{pl}))^2`. After complete unloading this is the rule of the paper. Without this factor, reloading after a small unloading would have a negative stiffness.
  * :math:`\varepsilon_{pl}` never decreases and is always computed from the envelope stress. The line that returns to the envelope does not exceed the envelope.
  * The factor for partial unloading is not calibrated with tests, and the response has not been compared with measured cyclic stress-strain curves.

.. figure:: figures/Concrete04/cyclic_white_noise.svg
  :align: center
  :width: 95%
  :figclass: align-center

  Response to cycles of increasing amplitude and to white noise, with the strain histories and the material of the `OpenSees Digital white-noise tests <https://openseesdigital.com/white-noise/uniaxial/>`_ by |mhscott|: $fc = 4 ksi, $ec = 0.002, $Ec = 3600 ksi, no tension, :math:`\varepsilon_y` = 0.0015.

Code Developed by: Laura Lowes, University of Washington and Michael Berry, University of Washington. Cyclic rules of Martinez-Rueda and Elnashai added by Marin Grubišić

Images Developed by |silvia|

.. [#Mander1988]  Mander, J. B., Priestley, M. J. N., and Park, R. (1988). "Theoretical stress-strain model for confined concrete." Journal of Structural Engineering ASCE, 114(8), 1804-1825.
.. [#Popovic1973] Popovics, S. (1973). " A numerical approach to the complete stress strain curve for concrete." Cement and concrete research, 3(5), 583-599.
.. [#Karsan1969]  Karsan, I. D., and Jirsa, J. O. (1969). "Behavior of concrete under compressive loading." Journal of Structural Division ASCE, 95(ST12).
.. [#MartinezRueda1997] Martinez-Rueda, J. E., and Elnashai, A. S. (1997). "Confined concrete model under cyclic load." Materials and Structures, 30, 139-147.
