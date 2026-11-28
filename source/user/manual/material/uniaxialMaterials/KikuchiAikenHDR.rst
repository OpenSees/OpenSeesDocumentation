.. _KikuchiAikenHDR:

KikuchiAikenHDR Material
************************

.. tabs::

   .. tab:: Tcl

      .. function:: uniaxialMaterial KikuchiAikenHDR $matTag $tp $ar $hr <-coGHU $cg $ch $cu> <-coMSS $rs $rf>

   .. tab:: Python

      .. code-block:: python

         ops.uniaxialMaterial('KikuchiAikenHDR', matTag, tp, ar, hr, <'-coGHU', cg, ch, cu>, <'-coMSS', rs, rf>)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $matTag, |integer|, unique uniaxial material tag
   $tp, |string|, "rubber type (see note 1)"
   $ar, |float|, "area of the rubber (m^2)"
   $hr, |float|, "total thickness of the rubber (m)"
   $cg $ch $cu, |float|, "correction coefficients for the equivalent shear modulus, the equivalent viscous damping ratio, and the ratio of the shear force at zero displacement (optional: default = 1.0)"
   $rs $rf, |float|, "reduction rates for the stiffness and the force (optional: default = 1.0; see note 3)"


.. rubric:: Discussion

This command is used to construct a KikuchiAikenHDR material, which produces the nonlinear hysteretic curves of high-damping rubber bearings (HDR).

.. figure:: figures/KikuchiAikenHDR/KikuchiAikenHDR_StressStrain.png
   :align: center
   :width: 45%

   Stress-strain response of the KikuchiAikenHDR material


.. note::

   #. The available rubber types, **$tp**, all valid up to 400% shear strain, are (the number can be given instead of the name):

      * **X0.6** (1): Bridgestone X0.6, standard compressive stress;
      * **X0.6-0MPa** (2): Bridgestone X0.6, zero compressive stress;
      * **X0.4** (3): Bridgestone X0.4, standard compressive stress;
      * **X0.4-0MPa** (4): Bridgestone X0.4, zero compressive stress;
      * **X0.3** (5): Bridgestone X0.3, standard compressive stress;
      * **X0.3-0MPa** (6): Bridgestone X0.3, zero compressive stress.
   #. The material uses SI units internally: **$ar** and **$hr** must be given in m\ :sup:`2` and m.
   #. **$rs** and **$rf** apply when the material is used in a multipleShearSpring (MSS) element. Recommended values are :math:`r_s = 1 / \sum_{i=0}^{n-1} \sin^2(\pi i / n)` and :math:`r_f = 1 / \sum_{i=0}^{n-1} \sin(\pi i / n)`, where :math:`n` is the number of springs, e.g. for :math:`n = 8`, :math:`r_s = 0.2500` and :math:`r_f = 0.1989`.

.. admonition:: Example:

   The following example defines an X0.6 high-damping rubber bearing with a rubber area of **0.36** m\ :sup:`2` and a total rubber thickness of **0.1** m.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            uniaxialMaterial KikuchiAikenHDR 1 X0.6 0.36 0.1

      .. tab:: Python

         .. code-block:: python

            ops.uniaxialMaterial('KikuchiAikenHDR', 1, 'X0.6', 0.36, 0.1)

Code Developed by: Masaru Kikuchi
