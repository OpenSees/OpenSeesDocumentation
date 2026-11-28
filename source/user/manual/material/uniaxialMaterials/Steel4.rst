.. _Steel4:

Steel4 Material
***************

.. tabs::

   .. tab:: Tcl

      .. function:: uniaxialMaterial Steel4 $matTag $fy $E0 <-asym> <-kin $bk $R0 $r1 $r2 <$bkc $R0c $r1c $r2c>> <-iso $bi $rhoi $bl $Ri $lyp <$bic $rhoic $blc $Ric>> <-ult $fu $Ru <$fuc $Ruc>> <-init $sigInit> <-mem $cycNum>

   .. tab:: Python

      .. code-block:: python

         ops.uniaxialMaterial('Steel4', matTag, fy, E0, '-asym', '-kin', bk, R0, r1, r2, ..., '-iso', bi, rhoi, bl, Ri, lyp, ..., '-ult', fu, Ru, ..., '-init', sigInit, '-mem', cycNum)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $matTag, |integer|, unique uniaxial material tag
   $fy, |float|, "yield strength, the same in tension and compression"
   $E0, |float|, initial stiffness
   -asym, |string|, "non-symmetric behaviour: the compression parameters (marked c) follow the tension ones in -kin, -iso and -ult (optional; must be given before those options)"
   -kin $bk $R0 $r1 $r2, |float|, "kinematic hardening (Menegotto-Pinto, as in Steel02): hardening ratio Ek/E0, and parameters of the elastic to hardening transition (optional: default = 0.0 50.0 0.1 0.15, i.e. no kinematic hardening; recommended: R0 = 20, r1 = 0.90, r2 = 0.15)"
   -iso $bi $rhoi $bl $Ri $lyp, |float|, "isotropic hardening: initial hardening ratio Ei/E0, position of the intersection of the initial and saturated asymptotes, saturated hardening ratio Eis/E0, exponent of the transition from initial to saturated hardening, and length of the yield plateau in units of fy/E0 (optional: default = no isotropic hardening)"
   -ult $fu $Ru, |float|, "ultimate strength limit: the response becomes perfectly plastic at $fu, and $Ru controls the transition from hardening to perfectly plastic (optional: default = no limit)"
   -init $sigInit, |float|, "initial stress at zero strain; its absolute value must be less than $fy (optional: default = 0.0)"
   -mem $cycNum, |integer|, "expected number of half-cycles for the load history memory; 0 turns the memory off (optional: default = 50)"


.. rubric:: Discussion

This command is used to construct a Steel4 material, a general uniaxial steel model with combined kinematic and isotropic hardening, an optional ultimate strength limit, and optional non-symmetric behaviour in tension and compression.

* **Kinematic hardening** follows the Menegotto-Pinto model, as in :ref:`Steel02 <steel02>`, with :math:`b_k = E_k / E_0` and the transition parameters :math:`R_0`, :math:`r_1` and :math:`r_2`.
* **Isotropic hardening** increases the yield strength as a function of the accumulated plastic strain, from an initial hardening ratio :math:`b_i` to a saturated one :math:`b_l`. A yield plateau of length :math:`l_{yp} \, f_y/E_0` can be defined.
* **Ultimate strength:** above :math:`f_u` the response is perfectly plastic; the isotropic hardening is also limited.
* **Load history memory:** the Menegotto-Pinto formulation overestimates the stress after small unloading-reloading cycles, as in Steel02. With the memory on, the kinematic part is forced to converge to the previous cycles, which corrects this.

.. figure:: figures/Steel4/Steel4_param_kin.png
   :align: center
   :width: 60%

   Kinematic hardening parameters (-kin)

.. figure:: figures/Steel4/Steel4_param_iso.png
   :align: center
   :width: 60%

   Isotropic hardening parameters (-iso)

.. figure:: figures/Steel4/Steel4_param_ult.png
   :align: center
   :width: 60%

   Ultimate strength limit parameters (-ult)

.. figure:: figures/Steel4/Steel4_param_asymk.png
   :align: center
   :width: 60%

   Non-symmetric kinematic hardening (-asym -kin)

.. figure:: figures/Steel4/Steel4_param_asymi.png
   :align: center
   :width: 60%

   Non-symmetric isotropic hardening (-asym -iso)

.. figure:: figures/Steel4/Steel4_param_init.png
   :align: center
   :width: 60%

   Initial stress (-init)

.. figure:: figures/Steel4/Steel4_param_mem.png
   :align: center
   :width: 60%

   Load history memory (-mem): response after small unloading-reloading cycles

.. note::

   #. Without **-kin**, the kinematic hardening ratio is 0, i.e. the response without other options is elastic-perfectly plastic.
   #. **-asym** must be given before **-kin**, **-iso** and **-ult**, as it sets the number of values these options read.
   #. Turning the memory off (**-mem 0**) reduces the memory used by the material.

.. admonition:: Example:

   The following example defines a Steel4 material with kinematic hardening only, then one with kinematic and isotropic hardening, an ultimate strength and an initial stress, in ksi units.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            uniaxialMaterial Steel4 1 60.0 29000.0 -kin 0.01 20.0 0.9 0.15
            uniaxialMaterial Steel4 2 60.0 29000.0 -kin 0.01 20.0 0.9 0.15 -iso 0.01 1.0 0.001 20.0 2.0 -ult 90.0 5.0 -init 10.0

      .. tab:: Python

         .. code-block:: python

            ops.uniaxialMaterial('Steel4', 1, 60.0, 29000.0, '-kin', 0.01, 20.0, 0.9, 0.15)
            ops.uniaxialMaterial('Steel4', 2, 60.0, 29000.0, '-kin', 0.01, 20.0, 0.9, 0.15, '-iso', 0.01, 1.0, 0.001, 20.0, 2.0, '-ult', 90.0, 5.0, '-init', 10.0)

Code Developed by: Adam Zsarnóczay
