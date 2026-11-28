.. _FPBearingPTV:

FPBearingPTV Element
^^^^^^^^^^^^^^^^^^^^

This command is used to construct a single friction pendulum bearing element object in which the coefficient of friction is a function of the instantaneous sliding velocity, the axial pressure on the bearing, and the temperature at the sliding surface. The constitutive modelling is otherwise similar to the :ref:`SingleFrictionPendulumBearing` element. The FPBearingPTV element has been verified and validated in accordance with the ASME guidelines; details are presented in Chapter 4 of [KumarEtAl2015a]_, and the friction model is described in [KumarEtAl2015b]_.

.. tabs::

   .. tab:: Tcl

      .. function:: element FPBearingPTV $eleTag $iNode $jNode $MuRef $IsPressureDependent $pRef $IsTemperatureDependent $Diffusivity $Conductivity $IsVelocityDependent $rateParameter $ReffectiveFP $Radius_Contact $kInitial $theMaterialA $theMaterialB $theMaterialC $theMaterialD $x1 $x2 $x3 $y1 $y2 $y3 $shearDist $doRayleigh $mass $iter $tol $unit

   .. tab:: Python

      .. code-block:: python

         ops.element('FPBearingPTV', eleTag, iNode, jNode, MuRef, IsPressureDependent, pRef, IsTemperatureDependent, Diffusivity, Conductivity, IsVelocityDependent, rateParameter, ReffectiveFP, Radius_Contact, kInitial, theMaterialA, theMaterialB, theMaterialC, theMaterialD, x1, x2, x3, y1, y2, y3, shearDist, doRayleigh, mass, iter, tol, unit)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $eleTag, |integer|, unique element object tag
   $iNode $jNode, 2 |integer|, end nodes
   $MuRef, |float|, reference coefficient of friction
   $IsPressureDependent, |integer|, 1 if the coefficient of friction is a function of the instantaneous axial pressure; 0 otherwise
   $pRef, |float|, reference axial pressure (the bearing pressure under static loads)
   $IsTemperatureDependent, |integer|, 1 if the coefficient of friction is a function of the instantaneous temperature at the sliding surface; 0 otherwise
   $Diffusivity, |float|, thermal diffusivity of steel
   $Conductivity, |float|, thermal conductivity of steel
   $IsVelocityDependent, |integer|, 1 if the coefficient of friction is a function of the instantaneous sliding velocity; 0 otherwise
   $rateParameter, |float|, the exponent that determines the shape of the coefficient of friction versus sliding velocity curve
   $ReffectiveFP, |float|, effective radius of curvature of the sliding surface of the bearing
   $Radius_Contact, |float|, radius of the contact area at the sliding surface
   $kInitial, |float|, lateral stiffness of the sliding bearing before sliding begins
   $theMaterialA, |integer|, tag of the UniaxialMaterial in the axial direction
   $theMaterialB, |integer|, tag of the UniaxialMaterial in the torsional direction
   $theMaterialC, |integer|, tag of the UniaxialMaterial for rocking about the local y-axis
   $theMaterialD, |integer|, tag of the UniaxialMaterial for rocking about the local z-axis
   $x1 $x2 $x3, 3 |float|, vector components defining the local x-axis
   $y1 $y2 $y3, 3 |float|, vector components defining the local y-axis
   $shearDist, |float|, shear distance from iNode as a fraction of the element length
   $doRayleigh, |integer|, 1 to include Rayleigh damping from the bearing; 0 otherwise
   $mass, |float|, element mass
   $iter, |integer|, maximum number of iterations to satisfy the equilibrium of the element
   $tol, |float|, convergence tolerance to satisfy the equilibrium of the element
   $unit, |integer|, "tag to identify the unit system: 1 = N, m, s, C; 2 = kN, m, s, C; 3 = N, mm, s, C; 4 = kN, mm, s, C; 5 = lb, in, s, C; 6 = kip, in, s, C; 7 = lb, ft, s, C; 8 = kip, ft, s, C"

**Updating the coefficient of friction during the analysis**

The coefficient of friction, :math:`\mu`, is updated at each step from the sliding velocity :math:`v`, the temperature at the sliding surface :math:`T`, and the axial pressure :math:`p`:

.. math::

   k_v = 1 - 0.5 e^{-a v}

   k_p = 0.70^{\left( p - p_0 \right) / 50}

   k_T = 0.79 \left( 0.70^{T/50} + 0.40 \right)

   \mu(p, T, v) = \mu_{ref} \, k_p \, k_T \, k_v

where :math:`k_v`, :math:`k_p` and :math:`k_T` are the factors that account for the sliding velocity, axial pressure and temperature; :math:`a` is the rate parameter that determines the shape of the :math:`k_v` versus :math:`v` curve; :math:`p_0` is the reference axial pressure; and :math:`\mu_{ref}` is the coefficient of friction at the reference axial pressure :math:`p_0`, measured at a temperature of 20 °C at a high sliding velocity (e.g., 1000 mm/s). A factor is set to 1 when the corresponding dependency flag is 0.

.. note::

   #. The element is three-dimensional and requires ``-ndm 3 -ndf 6``.

   #. In addition to the standard queries ``force`` (or ``globalForce``), ``localForce``, ``basicForce``, ``localDisplacement``, ``basicDisplacement`` (or ``basicDeformation``) and ``material $matNum ...``, the following queries can be used when creating an :ref:`elementRecorder`: ``Temperature`` (the temperature at the sliding surface), ``MuFactors`` (or ``FrictionFactors``, the three factors :math:`k_p`, :math:`k_T` and :math:`k_v` in sequence), ``MuAdjusted`` (the adjusted coefficient of friction), and ``HeatFlux``.

.. admonition:: Example

   A single concave sliding bearing in SI units (N, m, s, C), with the coefficient of friction a function of the axial pressure, the temperature and the sliding velocity.

   1. **Tcl Code**

   .. code-block:: tcl

      set g 9.81
      set R 2.2352;          # effective radius
      set Mu_Ref 0.06;       # reference coefficient of friction
      set p_Ref 50.0e6;      # reference pressure
      set DF 4.44e-6;        # thermal diffusivity of steel
      set TK 18.0;           # thermal conductivity of steel
      set a 100.0;           # rate parameter
      set Radius 0.2;        # radius of contact area
      set uy 0.001;          # displacement at which sliding starts
      set pi [expr acos(-1.0)]
      set W [expr $p_Ref*$pi*$Radius*$Radius];  # axial load on the bearing
      set kInit [expr $W*$Mu_Ref/$uy]

      element FPBearingPTV 1 1 2 $Mu_Ref 1 $p_Ref 1 $DF $TK 1 $a $R $Radius $kInit 1 2 3 4 0.0 0.0 1.0 1.0 0.0 0.0 0.0 0 0.0 100 1.0e-8 1

      recorder Element -file Temperature.out -time -ele 1 Temperature
      recorder Element -file Mu.out -time -ele 1 MuAdjusted
      recorder Element -file MuFactors.out -time -ele 1 MuFactors

   2. **Python Code**

   .. code-block:: python

      import math
      R, Mu_Ref, p_Ref = 2.2352, 0.06, 50.0e6
      DF, TK, a = 4.44e-6, 18.0, 100.0
      Radius, uy = 0.2, 0.001
      W = p_Ref*math.pi*Radius**2
      kInit = W*Mu_Ref/uy

      ops.element('FPBearingPTV', 1, 1, 2, Mu_Ref, 1, p_Ref, 1, DF, TK, 1, a, R, Radius, kInit, 1, 2, 3, 4,
                  0.0, 0.0, 1.0, 1.0, 0.0, 0.0, 0.0, 0, 0.0, 100, 1.0e-8, 1)

      ops.recorder('Element', '-file', 'Temperature.out', '-time', '-ele', 1, 'Temperature')
      ops.recorder('Element', '-file', 'Mu.out', '-time', '-ele', 1, 'MuAdjusted')
      ops.recorder('Element', '-file', 'MuFactors.out', '-time', '-ele', 1, 'MuFactors')

Code Developed by: Manish Kumar, University at Buffalo, SUNY.

.. [KumarEtAl2015a] Kumar, M., Whittaker, A.S., and Constantinou, M.C. (2015). "Seismic isolation of nuclear power plants using sliding bearings." Report MCEER-15-0006, University at Buffalo, State University of New York, Buffalo, NY.

.. [KumarEtAl2015b] Kumar, M., Whittaker, A.S., and Constantinou, M.C. (2015). "Characterizing friction in sliding isolation bearings." Earthquake Engineering and Structural Dynamics, 44(9), 1409-1425.
