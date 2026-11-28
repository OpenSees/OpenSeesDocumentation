.. _YamamotoBiaxialHDR:

YamamotoBiaxialHDR Element
^^^^^^^^^^^^^^^^^^^^^^^^^^

This command is used to construct a YamamotoBiaxialHDR element object, which is defined by two nodes. This element can be used to represent the isotropic behavior of a high-damping rubber bearing in the local y-z plane, using the model of [YamamotoEtAl2012]_.

.. tabs::

   .. tab:: Tcl

      .. function:: element YamamotoBiaxialHDR $eleTag $iNode $jNode $Tp $DDo $DDi $Hr <-coRS $cr $cs> <-orient <$x1 $x2 $x3> $y1 $y2 $y3> <-mass $m>

   .. tab:: Python

      .. code-block:: python

         ops.element('YamamotoBiaxialHDR', eleTag, iNode, jNode, Tp, DDo, DDi, Hr, <'-coRS', cr, cs>, <'-orient', <x1, x2, x3>, y1, y2, y3>, <'-mass', m>)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $eleTag, |integer|, unique element object tag
   $iNode $jNode, 2 |integer|, end nodes
   $Tp, |integer|, compound type of the rubber; 1 = X0.6R manufactured by Bridgestone Corporation
   $DDo, |float|, outer diameter [m]
   $DDi, |float|, bore diameter [m]
   $Hr, |float|, total thickness of the rubber layers [m]
   $cr $cs, 2 |float|, coefficients for the shear stress components :math:`\tau_r` and :math:`\tau_s` (optional: default = 1.0 1.0)
   $x1 $x2 $x3, |listFloat|, vector components in global coordinates defining the local x-axis
   $y1 $y2 $y3, |listFloat|, vector components in global coordinates defining the local y-axis
   $m, |float|, element mass [kg] (optional: default = 0.0)

.. figure:: figures/YamamotoBiaxialHDR/YamamotoBiaxialHDR_Model.png
   :align: center
   :width: 300px
   :figclass: align-center

   YamamotoBiaxialHDR element model

.. note::

   #. The element requires ``-ndm 3 -ndf 6``. The model parameters are in SI units (m, kg), as indicated above.

   #. Valid queries to the YamamotoBiaxialHDR element when creating an :ref:`elementRecorder` are ``force`` (or ``globalForce``), ``localForce``, ``basicForce``, ``localDisplacement``, and ``basicDeformation`` (or ``basicDisplacement``).

.. admonition:: Example

   YamamotoBiaxialHDR element for a bearing of the X0.6R compound with an outer diameter of 1.300 m, a bore diameter of 0.030 m, and a total rubber thickness of 0.261 m, with the local x-axis along the global z-axis.

   1. **Tcl Code**

   .. code-block:: tcl

      element YamamotoBiaxialHDR 1 1 2 1 1.300 0.030 0.261 -orient 0 0 1 1 0 0

   2. **Python Code**

   .. code-block:: python

      ops.element('YamamotoBiaxialHDR', 1, 1, 2, 1, 1.300, 0.030, 0.261, '-orient', 0, 0, 1, 1, 0, 0)

Code Developed by: Masaru Kikuchi.

.. [YamamotoEtAl2012] Yamamoto, M., Minewaki, S., Yoneda, H., and Higashino, M. (2012). "Nonlinear behavior of high-damping rubber bearings under horizontal bidirectional loading: full-scale tests and analytical modeling." Earthquake Engineering and Structural Dynamics, 41, 1845-1860.
