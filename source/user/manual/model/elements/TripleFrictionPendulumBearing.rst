.. _TripleFrictionPendulumBearing:

TFP Element
^^^^^^^^^^^

This command is used to construct a Triple Friction Pendulum (TFP) bearing element object, which is defined by two nodes. The element can have zero length or the appropriate bearing height. The bearing has unidirectional (2D) or coupled (3D) friction properties (with post-yield stiffening due to the concave sliding surfaces) for the shear deformations. The element models the four sliding interfaces of the bearing, with the geometry and friction coefficient of each surface given directly. The element is described in [BeckerMahin2012]_.

For the triple friction pendulum element of Dao et al., which uses friction models and accounts for vertical-horizontal coupling, see :ref:`TripleFrictionPendulum`. For the element that also accounts for heating of the sliding surfaces, see :ref:`TripleFrictionPendulumX`.

.. tabs::

   .. tab:: Tcl

      .. function:: element TFP $eleTag $iNode $jNode $R1 $R2 $R3 $R4 $D1 $D2 $D3 $D4 $d1 $d2 $d3 $d4 $mu1 $mu2 $mu3 $mu4 $h1 $h2 $h3 $h4 $H0 <$colLoad <$vYield <$K>>>

   .. tab:: Python

      .. code-block:: python

         ops.element('TFP', eleTag, iNode, jNode, R1, R2, R3, R4, D1, D2, D3, D4, d1, d2, d3, d4, mu1, mu2, mu3, mu4, h1, h2, h3, h4, H0, <colLoad, <vYield, <K>>>)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $eleTag, |integer|, unique element object tag
   $iNode $jNode, 2 |integer|, end nodes
   $R1 $R2 $R3 $R4, 4 |float|, radii of the inner bottom; inner top; outer bottom; and outer top sliding surfaces
   $D1 $D2 $D3 $D4, 4 |float|, diameters of the inner bottom; inner top; outer bottom; and outer top sliding surfaces
   $d1 $d2 $d3 $d4, 4 |float|, diameters of the inner bottom; inner top; outer bottom; and outer top sliders
   $mu1 $mu2 $mu3 $mu4, 4 |float|, friction coefficients of the inner bottom; inner top; outer bottom; and outer top sliding surfaces
   $h1 $h2 $h3 $h4, 4 |float|, heights from the inner bottom; inner top; outer bottom; and outer top sliding surfaces to the center of the bearing
   $H0, |float|, total height of the bearing
   $colLoad, |float|, initial axial load on the bearing; only used for the first time step after which the load comes from the model (optional: default = 10.0)
   $vYield, |float|, yield displacement of the friction (hysteretic) component of each sliding surface (optional: default = 1.0e12; see note 3)
   $K, |float|, stiffness of the vertical spring (dof 2 in 2D; dof 3 in 3D) (optional: default = 1.0e12)

.. figure:: figures/TFP/TFPwH0.gif
   :align: center
   :figclass: align-center

   TFP bearing geometry

.. figure:: figures/TFP/TFP_displaced.gif
   :align: center
   :figclass: align-center

   TFP bearing in a displaced position

.. figure:: figures/TFP/TFP_backbone.gif
   :align: center
   :figclass: align-center

   TFP bearing force-displacement backbone

.. note::

   #. The element can be used in a 2D model (``-ndm 2`` with ``-ndf 2`` or ``3``) or a 3D model (``-ndm 3`` with ``-ndf 3`` or ``6``).

   #. Valid queries to the TFP element when creating an :ref:`elementRecorder` are ``force`` (or ``globalForce``), ``relativeDisp`` (or ``v``), and ``plasticDisp`` (or ``vp``). ``relativeDisp`` gives the relative displacements between the sliding components of the bearing (the rotation times the respective radius), four values per horizontal direction (eight values in 3D). ``plasticDisp`` gives the plastic displacements associated with ``relativeDisp``. In 2D only the short names ``v`` and ``vp`` are recognized.

   #. The initial stiffness of the friction component of each sliding surface is the friction force divided by ``$vYield``. With the default of 1.0e12 this stiffness is effectively zero and the sliding surfaces never reach their friction force, so ``$vYield`` should always be given, e.g. 0.01 in inches or a similarly small displacement in the model units. Note that if ``$vYield`` is given, ``$K`` must also be given.

.. admonition:: Example

   TFP element with the geometry and friction coefficients of the bearing in [BeckerMahin2012]_ (units of inches), an initial axial load of 45.0, a yield displacement of 0.01 and a vertical stiffness of 1.0e12.

   1. **Tcl Code**

   .. code-block:: tcl

      element TFP 1 1 2 12.0 12.0 88.0 88.0 12.0 12.0 44.0 44.0 8.0 8.0 12.5 12.5 0.02 0.02 0.09 0.12 3.0 3.0 4.5 4.5 12.5 45.0 0.01 1.0e12

   2. **Python Code**

   .. code-block:: python

      ops.element('TFP', 1, 1, 2, 12.0, 12.0, 88.0, 88.0, 12.0, 12.0, 44.0, 44.0,
                  8.0, 8.0, 12.5, 12.5, 0.02, 0.02, 0.09, 0.12, 3.0, 3.0, 4.5, 4.5,
                  12.5, 45.0, 0.01, 1.0e12)

Code Developed by: Tracy Becker, University of California, Berkeley.

.. [BeckerMahin2012] Becker, T.C. and Mahin, S.A. (2012). "Experimental and analytical study of the bi-directional behavior of the triple friction pendulum isolator." Earthquake Engineering and Structural Dynamics. (`Link to article <https://doi.org/10.1002/eqe.1133>`__)
