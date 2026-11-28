.. _ElastomericX:

ElastomericX Element
^^^^^^^^^^^^^^^^^^^^

This command is used to construct an ElastomericX bearing element object in three dimensions. The 3D continuum geometry of an elastomeric bearing is modeled as a 2-node, 12 DOF discrete element. This is an extension of the :ref:`ElastomericBearingBoucWen` element. The element uses the geometric and material properties of the bearing to form the material models in the six basic directions internally, and the time-dependent values of the mechanical properties (e.g., vertical stiffness, buckling load capacity) can be recorded using the ``Parameters`` recorder query. The element is described in [KumarEtAl2014]_.

.. tabs::

   .. tab:: Tcl

      .. function:: element ElastomericX $eleTag $Nd1 $Nd2 $Fy $alpha $Gr $Kbulk $D1 $D2 $ts $tr $n <$x1 $x2 $x3 $y1 $y2 $y3> <$kc> <$PhiM> <$ac> <$sDratio> <$m> <$cd> <$tc> <$tag1> <$tag2> <$tag3> <$tag4>

   .. tab:: Python

      .. code-block:: python

         ops.element('ElastomericX', eleTag, Nd1, Nd2, Fy, alpha, Gr, Kbulk, D1, D2, ts, tr, n, <x1, x2, x3, y1, y2, y3>, <kc>, <PhiM>, <ac>, <sDratio>, <m>, <cd>, <tc>, <tag1>, <tag2>, <tag3>, <tag4>)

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
   $tag1, |integer|, 1 to include cavitation and post-cavitation; 0 to exclude (optional: default = 0)
   $tag2, |integer|, 1 to include buckling load variation; 0 to exclude (optional: default = 0)
   $tag3, |integer|, 1 to include horizontal stiffness variation; 0 to exclude (optional: default = 0)
   $tag4, |integer|, 1 to include vertical stiffness variation; 0 to exclude (optional: default = 0)

.. important::

   Because the input ``$Fy`` is the yield strength, the characteristic strength of the bearing is :math:`Q_d = F_y (1 - \alpha)`. The user should distinguish between the yield strength and the characteristic strength.

.. figure:: figures/ElastomericX/Elastomeric3DModel.png
   :align: center
   :figclass: align-center

   Physical continuum model

.. figure:: figures/ElastomericX/ElastomericDiscreteSpring.png
   :align: center
   :figclass: align-center

   Discrete spring representation

**Material models**

The element has six springs in its six basic directions:

#. **Axial:** a model for the behavior of elastomeric bearings in cyclic tension, including cavitation and post-cavitation [KumarEtAl2015Cav]_.
#. **Shear (two directions):** a special case of the Bouc-Wen model, extended for bidirectional motion by [NagarajaiahEtAl1991]_. The two shear springs are coupled.
#. **Torsion:** linear elastic.
#. **Rotation (two directions):** linear elastic.

The two shear springs are coupled with each other; all other springs are uncoupled. The off-diagonal terms for the interaction between the axial and shear directions, and between the axial and rotational directions, are not included, which follows the two-spring model of [KohKelly1987]_. The basic force vector and stiffness matrix are

.. math::

   \mathbf{f}_b = \begin{bmatrix} F_{axial} & F_{shear1} & F_{shear2} & F_{torsion} & F_{rotation1} & F_{rotation2} \end{bmatrix}^T

.. math::

   \mathbf{K}_b = \begin{bmatrix}
   K_{axial} & 0 & 0 & 0 & 0 & 0 \\
   0 & K_{shear1} & K_{shear12} & 0 & 0 & 0 \\
   0 & K_{shear21} & K_{shear2} & 0 & 0 & 0 \\
   0 & 0 & 0 & K_{torsion} & 0 & 0 \\
   0 & 0 & 0 & 0 & K_{rotation1} & 0 \\
   0 & 0 & 0 & 0 & 0 & K_{rotation2}
   \end{bmatrix}

**Characteristics included with the tags**

#. Cavitation and post-cavitation behavior in tension (``$tag1``)
#. Variation of the buckling load capacity with horizontal displacement (``$tag2``)
#. Variation of the horizontal stiffness with axial load (``$tag3``)
#. Variation of the vertical stiffness with horizontal displacement (``$tag4``)

Recommendations from [KumarEtAl2015NED]_:

* ``$tag1`` only affects the behavior in tension; it is not significant for the shear response.
* ``$tag2`` is recommended. It affects the compressive capacity and the shear stiffness, and causes softening at large axial loads.
* ``$tag3`` is recommended when the axial load is larger than 10% of the buckling load capacity. Using ``$tag2`` and ``$tag3`` together gives greater softening.
* ``$tag4`` is not significant for the shear response; use it when the axial response is of interest.

.. note::

   #. The element requires ``-ndm 3 -ndf 6``.

   #. The optional arguments are positional. To give any of them, the six orientation vector components must be given first; then ``$kc``, ``$PhiM``, ... may be given in order, each requiring all of the ones before it.

   #. Valid queries to the ElastomericX element when creating an :ref:`elementRecorder` are ``force`` (or ``globalForce``), ``localForce``, ``basicForce``, ``localDisplacement``, ``basicDeformation`` (or ``basicDisplacement``), ``hystereticParameter``, ``dzdu``, ``basicStiffness`` and ``Parameters``. The ``Parameters`` query outputs, in order, the cavitation force (:math:`F_{cn}`), the buckling load capacity (:math:`F_{crn}`), the vertical stiffness (:math:`K_v`), and the horizontal stiffness (:math:`k_e`):

      .. code-block:: tcl

         recorder Element -file param.out -time -ele 1 Parameters

   #. The demand-to-capacity ratios for cavitation and buckling can be computed at each step by dividing the axial force in the bearing (from the ``basicForce`` query) by :math:`F_{cn}` and :math:`F_{crn}`. Cavitation or buckling occurs when the corresponding ratio exceeds 1.0.

   #. The element has been verified in accordance with the ASME guidelines.

.. admonition:: Example

   The following defines an ElastomericX element whose properties have been defined previously as Tcl variables, with the local x-axis along the global y-axis and the local y-axis along the global x-axis, and with cavitation and post-cavitation behavior included. An application to a low-damping rubber bearing tested under harmonic tensile loading [Warn2006]_ is shown in the figure below.

   1. **Tcl Code**

   .. code-block:: tcl

      element ElastomericX 1 1 2 $Fy $alpha $G $K $D1 $D2 $ts $tr $n 0 1 0 1 0 0 $kc $PhiM $ac 0.5 0.0 $cd $tc 1 0 0 0

   2. **Python Code**

   .. code-block:: python

      ops.element('ElastomericX', 1, 1, 2, Fy, alpha, G, K, D1, D2, ts, tr, n, 0, 1, 0, 1, 0, 0, kc, PhiM, ac, 0.5, 0.0, cd, tc, 1, 0, 0, 0)

.. figure:: figures/ElastomericX/EBWarnComparison.jpg
   :align: center
   :width: 500px
   :figclass: align-center

   Numerical and experimental response comparison

Code Developed by: Manish Kumar, University at Buffalo, SUNY.

.. [KumarEtAl2014] Kumar, M., Whittaker, A.S., and Constantinou, M.C. (2014). "An advanced numerical model of elastomeric seismic isolation bearings." Earthquake Engineering and Structural Dynamics, 43(13), 1955-1974.

.. [KumarEtAl2015Cav] Kumar, M., Whittaker, A.S., and Constantinou, M.C. (2015). "Experimental investigation of cavitation in elastomeric seismic isolation bearings." Engineering Structures, 101, 290-305.

.. [KumarEtAl2015NED] Kumar, M., Whittaker, A.S., and Constantinou, M.C. (2015). "Response of base-isolated nuclear structures to extreme earthquake shaking." Nuclear Engineering and Design, 295, 860-874.

.. [Warn2006] Warn, G.P. (2006). "The coupled horizontal-vertical response of elastomeric and lead-rubber seismic isolation bearings." PhD Dissertation, University at Buffalo, State University of New York.

.. [KohKelly1987] Koh, C.G. and Kelly, J.M. (1987). "Effects of axial load on elastomeric isolation bearings." Report UCB/EERC-86/12, Earthquake Engineering Research Center, University of California, Berkeley.

.. [NagarajaiahEtAl1991] Nagarajaiah, S., Reinhorn, A.M., and Constantinou, M.C. (1991). "Nonlinear dynamic analysis of 3-D base-isolated structures." Journal of Structural Engineering, 117(7), 2035-2054.
