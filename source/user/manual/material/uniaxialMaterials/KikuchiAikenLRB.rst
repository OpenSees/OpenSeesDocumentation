.. _KikuchiAikenLRB:

KikuchiAikenLRB Material
************************

.. tabs::

   .. tab:: Tcl

      .. function:: uniaxialMaterial KikuchiAikenLRB $matTag $type $ar $hr $gr $ap $tp $alph $beta <-T $temp> <-coKQ $rk $rq> <-coMSS $rs $rf>

   .. tab:: Python

      .. code-block:: python

         ops.uniaxialMaterial('KikuchiAikenLRB', matTag, type, ar, hr, gr, ap, tp, alph, beta, <'-T', temp>, <'-coKQ', rk, rq>, <'-coMSS', rs, rf>)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $matTag, |integer|, unique uniaxial material tag
   $type, |integer|, "rubber type: 1, lead-rubber bearing, up to 400% shear strain [1, 2]"
   $ar, |float|, "area of the rubber (m^2)"
   $hr, |float|, "total thickness of the rubber (m)"
   $gr, |float|, "shear modulus of the rubber (N/m^2)"
   $ap, |float|, "area of the lead plug (m^2)"
   $tp, |float|, "yield stress of the lead plug (N/m^2)"
   $alph, |float|, "shear modulus of the lead plug (N/m^2)"
   $beta, |float|, ratio of the initial stiffness to the yield stiffness
   $temp, |float|, "temperature (degrees C) (optional: default = 15)"
   $rk $rq, |float|, "reduction rates for the yield stiffness and the force at zero displacement (optional: default = 1.0)"
   $rs $rf, |float|, "reduction rates for the stiffness and the force (optional: default = 1.0; see note 2)"


.. rubric:: Discussion

This command is used to construct a KikuchiAikenLRB material, which produces the nonlinear hysteretic curves of lead-rubber bearings (LRB) [1]_ [2]_.

.. figure:: figures/KikuchiAikenLRB/KikuchiAikenLRB_ForceStrain.png
   :align: center
   :width: 45%

   Force-strain response of the KikuchiAikenLRB material


.. note::

   #. The material uses SI units internally: the arguments must be given in m, m\ :sup:`2` and N/m\ :sup:`2`.
   #. **$rs** and **$rf** apply when the material is used in a multipleShearSpring (MSS) element. Recommended values are :math:`r_s = 1 / \sum_{i=0}^{n-1} \sin^2(\pi i / n)` and :math:`r_f = 1 / \sum_{i=0}^{n-1} \sin(\pi i / n)`, where :math:`n` is the number of springs, e.g. for :math:`n = 8`, :math:`r_s = 0.2500` and :math:`r_f = 0.1989`.

.. admonition:: Example:

   The following example defines a lead-rubber bearing, in N and m units.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            uniaxialMaterial KikuchiAikenLRB 1 1 0.5 0.2 0.39e6 0.0314 8.33e6 0.588e6 13.0

      .. tab:: Python

         .. code-block:: python

            ops.uniaxialMaterial('KikuchiAikenLRB', 1, 1, 0.5, 0.2, 0.39e6, 0.0314, 8.33e6, 0.588e6, 13.0)

.. [1] Kikuchi, M., Nakamura, T. and Aiken, I.D. "Three-Dimensional Analysis for Square Seismic Isolation Bearings under Large Shear Deformations and High Axial Loads", Earthquake Engineering and Structural Dynamics, 39, 1513-1531, 2010.
.. [2] Kikuchi, M., Aiken, I.D. and Kasalanati, A. "Simulation Analysis for the Ultimate Behavior of Full-Scale Lead-Rubber Seismic Isolation Bearings", Proceedings of the 15th World Conference on Earthquake Engineering, Lisbon, Paper No. 1688, 2012.

Code Developed by: Masaru Kikuchi
