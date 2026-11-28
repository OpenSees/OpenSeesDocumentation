.. _LeadRubberX:

LeadRubberX Element
^^^^^^^^^^^^^^^^^^^

This command is used to construct a LeadRubberX bearing element object in three dimensions. The 3D continuum geometry of a lead rubber bearing is modeled as a 2-node, 12 DOF discrete element. This is an extension of the :ref:`ElastomericX` element that also accounts for the strength degradation in shear caused by the heating of the lead core. The element uses the geometric and material properties of the bearing to form the material models in the six basic directions internally, and the time-dependent values of the mechanical properties (e.g., vertical stiffness, buckling load capacity, temperature at the lead core, yield strength) can be recorded using the ``Parameters`` recorder query.

.. tabs::

   .. tab:: Tcl

      .. function:: element LeadRubberX $eleTag $Nd1 $Nd2 $Fy $alpha $Gr $Kbulk $D1 $D2 $ts $tr $n <$x1 $x2 $x3 $y1 $y2 $y3> <$kc> <$PhiM> <$ac> <$sDratio> <$m> <$cd> <$tc> <$qL> <$cL> <$kS> <$aS> <$tag1> <$tag2> <$tag3> <$tag4> <$tag5>

   .. tab:: Python

      .. code-block:: python

         ops.element('LeadRubberX', eleTag, Nd1, Nd2, Fy, alpha, Gr, Kbulk, D1, D2, ts, tr, n, <x1, x2, x3, y1, y2, y3>, <kc>, <PhiM>, <ac>, <sDratio>, <m>, <cd>, <tc>, <qL>, <cL>, <kS>, <aS>, <tag1>, <tag2>, <tag3>, <tag4>, <tag5>)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $eleTag, |integer|, unique element object tag
   $Nd1 $Nd2, 2 |integer|, end nodes
   $Fy, |float|, yield strength
   $alpha, |float|, post-yield stiffness ratio
   $Gr, |float|, shear modulus of elastomeric bearing
   $Kbulk, |float|, bulk modulus of rubber
   $D1, |float|, internal diameter
   $D2, |float|, outer diameter (excluding cover thickness)
   $ts, |float|, single steel shim layer thickness
   $tr, |float|, single rubber layer thickness
   $n, |integer|, number of rubber layers
   $x1 $x2 $x3, |listFloat|, vector components in global coordinates defining local x-axis (optional)
   $y1 $y2 $y3, |listFloat|, vector components in global coordinates defining local y-axis (optional)
   $kc, |float|, cavitation parameter (optional: default = 10.0)
   $PhiM, |float|, damage parameter (optional: default = 0.5)
   $ac, |float|, strength reduction parameter (optional: default = 1.0)
   $sDratio, |float|, shear distance from iNode as a fraction of the element length (optional: default = 0.5)
   $m, |float|, element mass (optional: default = 0.0)
   $cd, |float|, viscous damping parameter (optional: default = 0.0)
   $tc, |float|, cover thickness (optional: default = 0.0)
   $qL, |float|, density of lead (optional: default = 11200 kg/m\ :sup:`3`)
   $cL, |float|, specific heat of lead (optional: default = 130 N-m/kg °C)
   $kS, |float|, thermal conductivity of steel (optional: default = 50 W/m °C)
   $aS, |float|, thermal diffusivity of steel (optional: default = 1.41e-05 m\ :sup:`2`/s)
   $tag1, |integer|, 1 to include cavitation and post-cavitation; 0 to exclude (optional: default = 0)
   $tag2, |integer|, 1 to include buckling load variation; 0 to exclude (optional: default = 0)
   $tag3, |integer|, 1 to include horizontal stiffness variation; 0 to exclude (optional: default = 0)
   $tag4, |integer|, 1 to include vertical stiffness variation; 0 to exclude (optional: default = 0)
   $tag5, |integer|, 1 to include strength degradation in shear due to heating of the lead core; 0 to exclude (optional: default = 0)

.. important::

   The default values of the heating parameters (``$qL``, ``$cL``, ``$kS``, ``$aS``) are in SI units; users of imperial units must give values in their own units. Because the input ``$Fy`` is the yield strength, the characteristic strength of the bearing is :math:`Q_d = F_y (1 - \alpha)`. The user should distinguish between the yield strength and the characteristic strength.

.. figure:: figures/ElastomericX/Elastomeric3DModel.png
   :align: center
   :figclass: align-center

   Physical continuum model

.. figure:: figures/ElastomericX/ElastomericDiscreteSpring.png
   :align: center
   :figclass: align-center

   Discrete spring representation

**Material models**

The material models in the axial, torsional and rotational directions are the same as those of the :ref:`ElastomericX` element. In the two shear directions the element uses a special case of the Bouc-Wen model, extended for bidirectional motion by [NagarajaiahEtAl1991]_, combined with the model of [KalpakidisEtAl2010]_ for the strength degradation caused by the heating of the lead core. The basic force vector and stiffness matrix have the same form as those of the :ref:`ElastomericX` element.

**Characteristics included with the tags**

#. Cavitation and post-cavitation behavior in tension (``$tag1``)
#. Variation of the buckling load capacity with horizontal displacement (``$tag2``)
#. Variation of the horizontal stiffness with axial load (``$tag3``)
#. Variation of the vertical stiffness with horizontal displacement (``$tag4``)
#. Strength degradation in shear due to heating of the lead core (``$tag5``)

The recommendations for ``$tag1`` to ``$tag4`` are given on the :ref:`ElastomericX` page. ``$tag5`` is recommended for long-duration, low-frequency ground motions; its effect is more pronounced for shaking beyond the design basis earthquake.

.. note::

   #. The element requires ``-ndm 3 -ndf 6``.

   #. The optional arguments are positional, and the number of arguments given must be one of the combinations accepted by the element: the six orientation vector components; then ``$kc``; then ``$PhiM``; then ``$ac $sDratio $m $cd`` together; then ``$tc``; then ``$qL $cL $kS $aS`` together; then ``$tag1`` to ``$tag5`` one at a time.

   #. Valid queries to the LeadRubberX element when creating an :ref:`elementRecorder` are ``force`` (or ``globalForce``), ``localForce``, ``basicForce``, ``localDisplacement``, ``basicDeformation`` (or ``basicDisplacement``), ``hystereticParameter``, ``dzdu``, ``basicStiffness`` and ``Parameters``. The ``Parameters`` query outputs, in order, the cavitation force (:math:`F_{cn}`), the buckling load capacity (:math:`F_{crn}`), the vertical stiffness (:math:`K_v`), the horizontal stiffness (:math:`k_e`), the temperature at the lead core, and the yield strength (:math:`q_{Yield}`):

      .. code-block:: tcl

         recorder Element -file param.out -time -ele 1 Parameters

   #. The demand-to-capacity ratios for cavitation and buckling can be computed at each step by dividing the axial force in the bearing (from the ``basicForce`` query) by :math:`F_{cn}` and :math:`F_{crn}`. Cavitation or buckling occurs when the corresponding ratio exceeds 1.0.

   #. The element has been verified in accordance with the ASME guidelines, benchmarked against experimental data, and cross-checked against implementations in LS-DYNA and ABAQUS [KumarWhittaker2018]_.

.. admonition:: Example

   The following defines a LeadRubberX element whose properties have been defined previously as Tcl variables, with the local x-axis along the global y-axis and the local y-axis along the global x-axis, with the default heating parameters, and with the strength degradation due to heating of the lead core included. An application to a large lead rubber bearing tested under harmonic shear loading [KalpakidisEtAl2010]_ is shown in the figure below.

   1. **Tcl Code**

   .. code-block:: tcl

      element LeadRubberX 1 1 2 $Fy $alpha $G $K $D1 $D2 $ts $tr $n 0 1 0 1 0 0 $kc $PhiM $ac 0.5 0.0 $cd $tc 11200.0 130.0 50.0 1.41e-5 0 0 0 0 1

   2. **Python Code**

   .. code-block:: python

      ops.element('LeadRubberX', 1, 1, 2, Fy, alpha, G, K, D1, D2, ts, tr, n, 0, 1, 0, 1, 0, 0, kc, PhiM, ac, 0.5, 0.0, cd, tc, 11200.0, 130.0, 50.0, 1.41e-5, 0, 0, 0, 0, 1)

.. figure:: figures/LeadRubberX/LDRcomparison.png
   :align: center
   :width: 500px
   :figclass: align-center

   Numerical and experimental response comparison

Code Developed by: Manish Kumar, University at Buffalo, SUNY.

.. [KalpakidisEtAl2010] Kalpakidis, I.V., Constantinou, M.C., and Whittaker, A.S. (2010). "Modeling strength degradation in lead-rubber bearings under earthquake shaking." Earthquake Engineering and Structural Dynamics, 39(13), 1533-1549.

.. [KumarWhittaker2018] Kumar, M. and Whittaker, A.S. (2018). "Cross-platform implementation, verification and validation of advanced mathematical models of elastomeric seismic isolation bearings." Engineering Structures, 175, 926-943.
