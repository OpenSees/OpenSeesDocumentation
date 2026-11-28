.. _HDR:

HDR Element
^^^^^^^^^^^

This command is used to construct an HDR bearing element object in three dimensions. The 3D continuum geometry of a high damping rubber bearing is modeled as a 2-node, 12 DOF discrete element. This is the third element in the series of elements developed for analysis of base-isolated structures under extreme loading (the others being :ref:`ElastomericX` and :ref:`LeadRubberX`). The major difference between the HDR element and the ElastomericX element is the hysteretic model in shear: the HDR element uses the bidirectional model of [GrantEtAl2004]_ to capture the shear behavior of a high damping rubber bearing. The time-dependent values of the mechanical properties (e.g., vertical stiffness, buckling load capacity) can be recorded using the ``Parameters`` recorder query.

.. tabs::

   .. tab:: Tcl

      .. function:: element HDR $eleTag $Nd1 $Nd2 $Gr $Kbulk $D1 $D2 $ts $tr $n $a1 $a2 $a3 $b1 $b2 $b3 $c1 $c2 $c3 $c4 <$x1 $x2 $x3 $y1 $y2 $y3> <$kc> <$PhiM> <$ac> <$sDratio> <$m> <$tc>

   .. tab:: Python

      .. code-block:: python

         ops.element('HDR', eleTag, Nd1, Nd2, Gr, Kbulk, D1, D2, ts, tr, n, a1, a2, a3, b1, b2, b3, c1, c2, c3, c4, <x1, x2, x3, y1, y2, y3>, <kc>, <PhiM>, <ac>, <sDratio>, <m>, <tc>)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $eleTag, |integer|, unique element object tag
   $Nd1 $Nd2, 2 |integer|, end nodes
   $Gr, |float|, shear modulus of elastomeric bearing
   $Kbulk, |float|, bulk modulus of rubber
   $D1, |float|, internal diameter
   $D2, |float|, outer diameter (excluding cover thickness)
   $ts, |float|, single steel shim layer thickness
   $tr, |float|, single rubber layer thickness
   $n, |integer|, number of rubber layers
   $a1 $a2 $a3 $b1 $b2 $b3 $c1 $c2 $c3 $c4, 10 |float|, parameters of the Grant model [GrantEtAl2004]_
   $x1 $x2 $x3, |listFloat|, vector components in global coordinates defining local x-axis (optional)
   $y1 $y2 $y3, |listFloat|, vector components in global coordinates defining local y-axis (optional)
   $kc, |float|, cavitation parameter (optional: default = 10.0)
   $PhiM, |float|, damage parameter (optional: default = 0.5)
   $ac, |float|, strength reduction parameter (optional: default = 1.0)
   $sDratio, |float|, shear distance from iNode as a fraction of the element length (optional: default = 0.5)
   $m, |float|, element mass (optional: default = 0.0)
   $tc, |float|, cover thickness (optional: default = 0.0)

.. figure:: figures/ElastomericX/Elastomeric3DModel.png
   :align: center
   :figclass: align-center

   Physical continuum model

.. figure:: figures/ElastomericX/ElastomericDiscreteSpring.png
   :align: center
   :figclass: align-center

   Discrete spring representation

**Material models**

The basic force vector and stiffness matrix have the same form as those of the :ref:`ElastomericX` element. The P-Delta effect is not considered in the element, since geometric nonlinearity is accounted for explicitly. In addition to the shear model of [GrantEtAl2004]_, the element includes:

#. Degradation of the stiffness and damping in shear due to scragging
#. Cavitation and post-cavitation behavior in tension
#. Variation of the buckling load capacity with horizontal displacement
#. Variation of the vertical stiffness with horizontal displacement

.. note::

   #. The element requires ``-ndm 3 -ndf 6``.

   #. The optional arguments are positional. To give any of them, the six orientation vector components must be given first; then ``$kc``, ``$PhiM``, ... may be given in order, each requiring all of the ones before it.

   #. Valid queries to the HDR element when creating an :ref:`elementRecorder` are ``force`` (or ``globalForce``), ``localForce``, ``basicForce``, ``localDisplacement``, ``basicDeformation`` (or ``basicDisplacement``), ``EvolutionParameter``, ``basicStiffness`` and ``Parameters``. The ``Parameters`` query outputs, in order, the cavitation force (:math:`F_{cn}`), the buckling load capacity (:math:`F_{crn}`), and the vertical stiffness (:math:`K_v`):

      .. code-block:: tcl

         recorder Element -file param.out -time -ele 1 Parameters

   #. The demand-to-capacity ratios for cavitation and buckling can be computed at each step by dividing the axial force in the bearing (from the ``basicForce`` query) by :math:`F_{cn}` and :math:`F_{crn}`. Cavitation or buckling occurs when the corresponding ratio exceeds 1.0.

.. admonition:: Example

   The figures below compare the response of the HDR element with the test results for the high damping rubber bearing KL301 of [GrantEtAl2004]_ under cyclic shear loading at strain amplitudes of 50%, 100% and 200%, and under loading of increasing triangular amplitude.

   1. **Tcl Code**

   .. code-block:: tcl

      element HDR 1 1 2 $Gr $K $D1 $D2 $ts $tr $n $a1 $a2 $a3 $b1 $b2 $b3 $c1 $c2 $c3 $c4 0 0 1 1 0 0

   2. **Python Code**

   .. code-block:: python

      ops.element('HDR', 1, 1, 2, Gr, K, D1, D2, ts, tr, n, a1, a2, a3, b1, b2, b3, c1, c2, c3, c4, 0, 0, 1, 1, 0, 0)

.. list-table::
   :widths: 50 50

   * - .. figure:: figures/HDR/Strain50.png

          50% strain

     - .. figure:: figures/HDR/Strain100.png

          100% strain

   * - .. figure:: figures/HDR/Strain200.png

          200% strain

     - .. figure:: figures/HDR/StrainIT.png

          Increasing triangular

Code Developed by: Manish Kumar, University at Buffalo, SUNY.

.. [GrantEtAl2004] Grant, D.N., Fenves, G.L., and Whittaker, A.S. (2004). "Bidirectional modeling of high-damping rubber bearings." Journal of Earthquake Engineering, 8(sup001), 161-185.
