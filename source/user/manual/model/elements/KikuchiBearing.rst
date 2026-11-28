.. _KikuchiBearing:

KikuchiBearing Element
^^^^^^^^^^^^^^^^^^^^^^

This command is used to construct a KikuchiBearing element object, which is defined by two nodes. This element consists of a multiple shear spring model (MSS) and a multiple normal spring model (MNS) [KikuchiEtAl2012]_. The MSS represents the shear behavior of the bearing in the local y-z plane (see :ref:`MultipleShearSpring`) and the MNS represents the axial and rotational behavior.

.. tabs::

   .. tab:: Tcl

      .. function:: element KikuchiBearing $eleTag $iNode $jNode -shape $shape -size $size $totalRubber <-totalHeight $totalHeight> -nMSS $nMSS -matMSS $matMSSTag <-limDisp $limDisp> -nMNS $nMNS -matMNS $matMNSTag <-lambda $lambda> <-orient <$x1 $x2 $x3> $yp1 $yp2 $yp3> <-mass $m> <-noPDInput> <-noTilt> <-adjustPDOutput $ci $cj> <-doBalance $limFo $limFi $nIter>

   .. tab:: Python

      .. code-block:: python

         ops.element('KikuchiBearing', eleTag, iNode, jNode, '-shape', shape, '-size', size, totalRubber, <'-totalHeight', totalHeight>, '-nMSS', nMSS, '-matMSS', matMSSTag, <'-limDisp', limDisp>, '-nMNS', nMNS, '-matMNS', matMNSTag, <'-lambda', lambda>, <'-orient', <x1, x2, x3>, yp1, yp2, yp3>, <'-mass', m>, <'-noPDInput'>, <'-noTilt'>, <'-adjustPDOutput', ci, cj>, <'-doBalance', limFo, limFi, nIter>)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $eleTag, |integer|, unique element object tag
   $iNode $jNode, 2 |integer|, end nodes
   $shape, |string|, shape of the bearing: ``round`` or ``square``
   $size, |float|, diameter (round shape) or length of edge (square shape)
   $totalRubber, |float|, total thickness of the rubber layers
   $totalHeight, |float|, total height of the bearing (optional: default = distance between iNode and jNode)
   $nMSS, |integer|, number of springs in the MSS
   $matMSSTag, |integer|, tag of the UniaxialMaterial for the springs of the MSS
   $limDisp, |float|, minimum deformation to calculate the equivalent coefficient of the MSS (optional; see note 1)
   $nMNS, |integer|, number of springs in the MNS along one side; the MNS has ``$nMNS`` x ``$nMNS`` springs for both the round and square shapes
   $matMNSTag, |integer|, tag of the UniaxialMaterial for the springs of the MNS
   $lambda, |float|, parameter to calculate the compression modulus distribution on the MNS (optional; see note 2)
   $x1 $x2 $x3, |listFloat|, vector components in global coordinates defining the local x-axis
   $yp1 $yp2 $yp3, |listFloat|, vector components in global coordinates defining a vector that lies in the local x-y plane of the element
   $m, |float|, element mass (optional)
   -noPDInput, |string|, do not consider the P-Delta moment
   -noTilt, |string|, do not consider the tilt of the rigid link
   $ci $cj, 2 |float|, factors to adjust the P-Delta moment for the reaction forces at iNode and jNode (optional: default = 0.5 0.5)
   $limFo, |float|, tolerance of the external unbalanced force
   $limFi, |float|, tolerance of the internal unbalanced force
   $nIter, |integer|, number of iterations to remove the internal unbalanced force

.. figure:: figures/KikuchiBearing/KikuchiBearing_Model.png
   :align: center
   :width: 600px
   :figclass: align-center

   KikuchiBearing element model

.. note::

   #. If ``$limDisp`` is positive and the shear deformation of the MSS exceeds ``$limDisp``, the element calculates an equivalent coefficient to adjust the force and stiffness of the MSS. The adjusted force and stiffness of the MSS reproduce the behavior of the previously defined uniaxial material under monotonic loading in every direction.

   #. The recommended value of ``$lambda`` is :math:`\lambda = \frac{D}{t} \sqrt{\frac{3G}{K}}`, where :math:`D` is the size of the bearing (diameter or edge length), :math:`t` is the thickness of a rubber layer, and :math:`G` and :math:`K` are the shear and bulk moduli of the rubber. If ``$lambda`` is not given, the compression modulus is uniformly distributed on the MNS.

   #. The element requires ``-ndm 3 -ndf 6``.

   #. Valid queries to the KikuchiBearing element when creating an :ref:`elementRecorder` are ``force`` (or ``globalForce``), ``localForce``, ``basicForce``, ``localDisplacement``, and ``basicDeformation`` (or ``basicDisplacement``).

.. admonition:: Example

   KikuchiBearing element for a round bearing of diameter 1.016 with a total rubber thickness of 0.320, 8 springs in the MSS using material 1, and 30 x 30 springs in the MNS using material 2. To ignore the P-Delta effect add ``-noPDInput -noTilt``; to use a non-uniform compression modulus distribution add ``-lambda $lambda``.

   1. **Tcl Code**

   .. code-block:: tcl

      element KikuchiBearing 1 1 2 -shape round -size 1.016 0.320 -nMSS 8 -matMSS 1 -nMNS 30 -matMNS 2

   2. **Python Code**

   .. code-block:: python

      ops.element('KikuchiBearing', 1, 1, 2, '-shape', 'round', '-size', 1.016, 0.320, '-nMSS', 8, '-matMSS', 1, '-nMNS', 30, '-matMNS', 2)

Code Developed by: Ken Ishii and Masaru Kikuchi.

.. [KikuchiEtAl2012] Kikuchi, M., Aiken, I.D., and Kasalanati, A. (2012). "Simulation analysis for the ultimate behavior of full-scale lead-rubber seismic isolation bearings." 15th World Conference on Earthquake Engineering, Lisbon, Portugal, Paper No. 1688.
