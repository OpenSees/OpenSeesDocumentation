.. _SingleFrictionPendulumBearing:

SingleFPBearing Element
^^^^^^^^^^^^^^^^^^^^^^^

This command is used to construct a singleFPBearing element object, which is defined by two nodes. The iNode represents the concave sliding surface and the jNode represents the articulated slider. The element can have zero length or the appropriate bearing height. The bearing has unidirectional (2D) or coupled (3D) friction properties (with post-yield stiffening due to the concave sliding surface) for the shear deformations, and force-deformation behaviors defined by UniaxialMaterials in the remaining two (2D) or four (3D) directions. To capture the uplift behavior of the bearing, the user-specified UniaxialMaterial in the axial direction is modified for no-tension behavior. By default (sDratio = 0.0) P-Delta moments are entirely transferred to the concave sliding surface (iNode). It is important to note that rotations of the concave sliding surface (rotations at the iNode) affect the shear behavior of the bearing. To avoid the introduction of artificial viscous damping in the isolation system (sometimes referred to as "damping leakage in the isolation system"), the bearing element does not contribute to the Rayleigh damping by default. If the element has non-zero length, the local x-axis is determined from the nodal geometry unless the optional x-axis vector is specified in which case the nodal geometry is ignored and the user-defined orientation is utilized. For a friction pendulum bearing whose friction depends on pressure, velocity and temperature, see :ref:`FPBearingPTV`.

.. tabs::

   .. tab:: Tcl

      For a two-dimensional problem:

      .. function:: element singleFPBearing $eleTag $iNode $jNode $frnMdlTag $Reff $kInit -P $matTag -Mz $matTag <-orient $x1 $x2 $x3 $y1 $y2 $y3> <-shearDist $sDratio> <-doRayleigh> <-inclVertDisp> <-mass $m> <-iter $maxIter $tol> <-kFactUplift $kFact>

      For a three-dimensional problem:

      .. function:: element singleFPBearing $eleTag $iNode $jNode $frnMdlTag $Reff $kInit -P $matTag -T $matTag -My $matTag -Mz $matTag <-orient <$x1 $x2 $x3> $y1 $y2 $y3> <-shearDist $sDratio> <-doRayleigh> <-inclVertDisp> <-mass $m> <-iter $maxIter $tol> <-kFactUplift $kFact>

   .. tab:: Python

      For a two-dimensional problem:

      .. code-block:: python

         ops.element('singleFPBearing', eleTag, iNode, jNode, frnMdlTag, Reff, kInit, '-P', matTag, '-Mz', matTag, <'-orient', x1, x2, x3, y1, y2, y3>, <'-shearDist', sDratio>, <'-doRayleigh'>, <'-inclVertDisp'>, <'-mass', m>, <'-iter', maxIter, tol>, <'-kFactUplift', kFact>)

      For a three-dimensional problem:

      .. code-block:: python

         ops.element('singleFPBearing', eleTag, iNode, jNode, frnMdlTag, Reff, kInit, '-P', matTag, '-T', matTag, '-My', matTag, '-Mz', matTag, <'-orient', <x1, x2, x3>, y1, y2, y3>, <'-shearDist', sDratio>, <'-doRayleigh'>, <'-inclVertDisp'>, <'-mass', m>, <'-iter', maxIter, tol>, <'-kFactUplift', kFact>)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $eleTag, |integer|, unique element object tag
   $iNode $jNode, 2 |integer|, end nodes (iNode is the concave sliding surface and jNode is the articulated slider)
   $frnMdlTag, |integer|, tag associated with previously-defined :ref:`frictionModel`
   $Reff, |float|, effective radius of concave sliding surface
   $kInit, |float|, initial elastic stiffness in local shear direction
   -P $matTag, |integer|, tag associated with previously-defined UniaxialMaterial in axial direction
   -T $matTag, |integer|, tag associated with previously-defined UniaxialMaterial in torsional direction (3D only)
   -My $matTag, |integer|, tag associated with previously-defined UniaxialMaterial in moment direction around local y-axis (3D only)
   -Mz $matTag, |integer|, tag associated with previously-defined UniaxialMaterial in moment direction around local z-axis
   $x1 $x2 $x3, |listFloat|, vector components in global coordinates defining local x-axis (optional)
   $y1 $y2 $y3, |listFloat|, vector components in global coordinates defining local y-axis (optional)
   $sDratio, |float|, shear distance from iNode as a fraction of the element length (optional: default = 0.0)
   -doRayleigh, |string|, to include Rayleigh damping from the bearing (optional: default = no Rayleigh damping contribution)
   -inclVertDisp, |string|, to include the vertical displacement of the slider as it moves along the concave surface in the axial deformation (optional: default = not included)
   $m, |float|, element mass (optional: default = 0.0)
   $maxIter, |integer|, maximum number of iterations to undertake to satisfy element equilibrium (optional: default = 25)
   $tol, |float|, convergence tolerance to satisfy element equilibrium (optional: default = 1E-12)
   $kFact, |float|, factor applied to the initial element stiffness when uplift occurs (optional: default = 1E-6)

.. figure:: figures/SingleFPBearing/SingleFPBearingFig01.png
   :align: center
   :width: 600px
   :figclass: align-center

   SingleFPBearing element: shear force-deformation behavior, coupled 3D friction surface, and element geometry

.. note::

   #. If the element has zero length and optional orientation vectors are not specified, the local element axes coincide with the global axes. Otherwise the local z-axis is defined by the cross product between the x- and y-vectors specified on the command line.

   #. Because the friction force depends on the axial force and the slip rate, the element can be numerically sensitive. For dynamic analysis, a time step smaller than the one used for the same structure without isolators is recommended.

   #. If uplift occurs, impact can be encountered. In such cases it is recommended to use an integration method with numerical damping, and to add viscous damping to the axial material to dissipate the impact energy.

   #. Valid queries to the singleFPBearing element when creating an :ref:`elementRecorder` are ``force`` (or ``globalForce``), ``localForce``, ``basicForce``, ``localDisplacement``, ``basicDisplacement`` (or ``basicDeformation``), ``frictionModel ...`` (passed on to the friction model), and ``material $matNum matArg1 matArg2 ...``, where ``$matNum`` is the number (1 to 2 in 2D, 1 to 4 in 3D, in the order the materials appear in the command) of the material whose data is to be output.

.. admonition:: Example

   1. **Tcl Code**

   .. code-block:: tcl

      # 2D single concave friction pendulum bearing
      element singleFPBearing 1 1 2 1 34.68 250.0 -P 1 -Mz 2 -orient 0 1 0 -1 0 0

      # 3D single concave friction pendulum bearing
      element singleFPBearing 1 1 2 1 34.68 250.0 -P 1 -T 2 -My 3 -Mz 4 -orient 0 0 1 -1 0 0

   2. **Python Code**

   .. code-block:: python

      # 2D single concave friction pendulum bearing
      ops.element('singleFPBearing', 1, 1, 2, 1, 34.68, 250.0, '-P', 1, '-Mz', 2, '-orient', 0, 1, 0, -1, 0, 0)

      # 3D single concave friction pendulum bearing
      ops.element('singleFPBearing', 1, 1, 2, 1, 34.68, 250.0, '-P', 1, '-T', 2, '-My', 3, '-Mz', 4, '-orient', 0, 0, 1, -1, 0, 0)

Code Developed by: |andreas| at University of California, Berkeley.
