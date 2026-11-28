.. _TripleFrictionPendulum:

TripleFrictionPendulum Element
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

This command is used to construct a TripleFrictionPendulum element object, which is a three-dimensional element for triple friction pendulum bearings with variable friction coefficient models [DaoRyanEtAl2013]_ [Dao2012]_. The element accounts for the coupling between the vertical and horizontal responses, and for the bidirectional coupling of the two horizontal responses. Through the general friction models available, the friction coefficient can depend on the sliding velocity and the vertical force; simpler friction models (vertical force independent, velocity independent, or constant) can also be used. By simplifying the backbone curve, the element can also be used to model single and double friction pendulum bearings.

The horizontal normalized behavior is an extension to bidirectional loading of the unidirectional behavior presented by [FenzConstantinou2008]_ and [MorganMahin2011]_. The backbone curve is defined in terms of the effective radii of the pendulums, :math:`L_i = R_i - h_i`, and the displacement limits of the pendulums, as shown in the figures below. The overturning moment and the torsion caused by the eccentricity of the internal forces are distributed equally to the two end nodes. In the vertical direction the element is multi-linear elastic, with stiffness ``kvc`` in compression (from the vertical material) and ``$kvt`` in tension. A small, but not zero, tension stiffness is recommended for numerical stability; 10 N/m to 100 N/m works for most cases. A very small ratio ``$kvt``/``kvc`` can cause convergence problems during uplift.

.. tabs::

   .. tab:: Tcl

      .. function:: element TripleFrictionPendulum $eleTag $iNode $jNode $frnTag1 $frnTag2 $frnTag3 $vertMatTag $rotZMatTag $rotXMatTag $rotYMatTag $L1 $L2 $L3 $d1 $d2 $d3 $W $uy $kvt $minFv $tol

   .. tab:: Python

      .. code-block:: python

         ops.element('TripleFrictionPendulum', eleTag, iNode, jNode, frnTag1, frnTag2, frnTag3, vertMatTag, rotZMatTag, rotXMatTag, rotYMatTag, L1, L2, L3, d1, d2, d3, W, uy, kvt, minFv, tol)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $eleTag, |integer|, unique element object tag
   $iNode $jNode, 2 |integer|, end nodes
   $frnTag1 $frnTag2 $frnTag3, 3 |integer|, tags associated with previously-defined :ref:`frictionModel` objects at the three sliding interfaces
   $vertMatTag, |integer|, tag of a previously-defined UniaxialMaterial for the COMPRESSION behavior of the bearing (its initial stiffness is ``kvc``)
   $rotZMatTag $rotXMatTag $rotYMatTag, 3 |integer|, tags of previously-defined UniaxialMaterials for the rotational behavior about the 3-axis (torsion); 1-axis; and 2-axis
   $L1 $L2 $L3, 3 |float|, effective radii; :math:`L_i = R_i - h_i` (see figure 1)
   $d1 $d2 $d3, 3 |float|, displacement limits of the pendulums (see figure 1). The displacement limit of the bearing is :math:`2 d_1 + d_2 + d_3 + L_1 d_3 / L_3 - L_1 d_2 / L_2`
   $W, |float|, axial force used for the first trial of the first analysis step
   $uy, |float|, lateral displacement where sliding of the bearing starts; a value of 0.25 to 1 mm is recommended (a smaller value may cause convergence problems)
   $kvt, |float|, tension stiffness of the bearing
   $minFv, |float|, minimum compressive force (>= 0) used to compute the horizontal tangent stiffness matrix from the normalized tangent stiffness; see note 3
   $tol, |float|, relative tolerance for checking the convergence of the element; a value of 1e-10 to 1e-3 is recommended

.. figure:: figures/TripleFrictionPendulum/TPB_Nhan_Fig1.jpg
   :align: center
   :width: 500px
   :figclass: align-center

   Figure 1: Triple friction pendulum bearing geometry and parameters

.. figure:: figures/TripleFrictionPendulum/TPB_Nhan_Fig2.jpg
   :align: center
   :width: 400px
   :figclass: align-center

   Figure 2: Normalized backbone curve of the bearing

.. note::

   #. The element requires 6 degrees of freedom per node (``-ndm 3 -ndf 6``). The element's local coordinate system coincides with the global coordinate system, and the vertical axis must be axis 3.

   #. Because of the vertical-horizontal coupling, for vertically stiff structures the time step must be small enough to capture the high frequency components of the response.

   #. ``$minFv`` replaces the compressive force when the latter is smaller, which prevents a negative horizontal stiffness when the bearing uplifts. ``$minFv`` does not affect the vertical nodal force, which is always computed from ``kvc`` (or ``$kvt``) and the vertical deformation.

   #. Rayleigh damping is included in the element when the ``rayleigh`` command is used.

   #. The bearing height, used to compute the overturning moment caused by the horizontal force, is the vertical distance between the two end nodes.

   #. **Vertical-horizontal uncoupled bearing:** restrain the vertical displacement of the two nodes and set ``$minFv`` equal to the static vertical reaction of the bearing.

   #. **Neglecting rotational stiffness:** use materials with a very small stiffness for the three rotational directions. A value that is too small may cause convergence problems.

   #. Valid queries to the TripleFrictionPendulum element when creating an :ref:`elementRecorder` are ``force`` (or ``globalForce``), ``localForce``, ``basicForce``, ``localDisplacement``, ``basicDisplacement`` (or ``basicDeformation``), ``compDeformation`` (or ``compDisplacement``), ``frictionModel ...``, and ``material $matNum ...``.

.. admonition:: Example

   Triple friction pendulum bearing using three velocity and normal-force dependent friction models, an elastic vertical material with a stiffness of 1.e6, and elastic rotational materials. Lengths are in m; ``$W`` is the vertical load on the bearing.

   1. **Tcl Code**

   .. code-block:: tcl

      set W 1000.0
      frictionModel VelNormalFrcDep 1 [expr 0.012/pow($W,0.8-1.0)] 0.8 [expr 0.018/pow($W,0.7-1.0)] 0.7 25.0 0.0 0.0 3.0
      frictionModel VelNormalFrcDep 2 [expr 0.052/pow($W,0.8-1.0)] 0.8 [expr 0.075/pow($W,0.7-1.0)] 0.7 25.0 0.0 0.0 3.0
      frictionModel VelNormalFrcDep 3 [expr 0.12/pow($W,0.8-1.0)] 0.8 [expr 0.16/pow($W,0.7-1.0)] 0.7 25.0 0.0 0.0 3.0
      uniaxialMaterial Elastic 1 1.e6
      uniaxialMaterial Elastic 2 100.
      uniaxialMaterial Elastic 3 100.
      uniaxialMaterial Elastic 4 10.
      element TripleFrictionPendulum 1 1 2 1 2 3 1 4 2 3 0.36 1.25 1.25 0.1 0.2 0.2 $W 0.0005 1.0 0.1 1.E-5

   2. **Python Code**

   .. code-block:: python

      W = 1000.0
      ops.frictionModel('VelNormalFrcDep', 1, 0.012/W**(0.8-1.0), 0.8, 0.018/W**(0.7-1.0), 0.7, 25.0, 0.0, 0.0, 3.0)
      ops.frictionModel('VelNormalFrcDep', 2, 0.052/W**(0.8-1.0), 0.8, 0.075/W**(0.7-1.0), 0.7, 25.0, 0.0, 0.0, 3.0)
      ops.frictionModel('VelNormalFrcDep', 3, 0.12/W**(0.8-1.0), 0.8, 0.16/W**(0.7-1.0), 0.7, 25.0, 0.0, 0.0, 3.0)
      ops.uniaxialMaterial('Elastic', 1, 1.e6)
      ops.uniaxialMaterial('Elastic', 2, 100.)
      ops.uniaxialMaterial('Elastic', 3, 100.)
      ops.uniaxialMaterial('Elastic', 4, 10.)
      ops.element('TripleFrictionPendulum', 1, 1, 2, 1, 2, 3, 1, 4, 2, 3, 0.36, 1.25, 1.25, 0.1, 0.2, 0.2, W, 0.0005, 1.0, 0.1, 1.E-5)

Code Developed by: Nhan D. Dao, University of Nevada, Reno.

.. [DaoRyanEtAl2013] Dao, N.D., Ryan, K.L., Sato, E., and Sasaki, T. (2013). "Predicting the displacement of triple pendulum bearings in a full-scale shaking experiment using a three-dimensional element." Earthquake Engineering and Structural Dynamics, 42(11), 1677-1695. (`Link to article <https://doi.org/10.1002/eqe.2293>`__)

.. [Dao2012] Dao, N.D. (2012). "Seismic Response of a Full-scale 5-story Steel Frame Building Isolated by Triple Pendulum Bearings under 3D Excitations." PhD Dissertation, University of Nevada, Reno.

.. [FenzConstantinou2008] Fenz, D.M. and Constantinou, M.C. (2008). "Spherical sliding isolation bearings with adaptive behavior: Theory." Earthquake Engineering and Structural Dynamics, 37(2), 163-183.

.. [MorganMahin2011] Morgan, T.A. and Mahin, S.A. (2011). "The use of innovative base isolation systems to achieve complex seismic performance objectives." PEER Report 2011/06, Pacific Earthquake Engineering Research Center, University of California, Berkeley.
