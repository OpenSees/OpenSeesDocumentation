.. _MultipleShearSpring:

MultipleShearSpring Element
^^^^^^^^^^^^^^^^^^^^^^^^^^^

This command is used to construct a multipleShearSpring (MSS) element object, which is defined by two nodes. This element consists of a series of identical shear springs arranged radially to represent the isotropic behavior in the local y-z plane [WadaHirose1989]_. The command name ``MSS`` is an alias for ``multipleShearSpring``.

.. tabs::

   .. tab:: Tcl

      .. function:: element multipleShearSpring $eleTag $iNode $jNode $nSpring -mat $matTag <-lim $dsp> <-orient <$x1 $x2 $x3> $yp1 $yp2 $yp3> <-mass $m>

      .. function:: element multipleShearSpring $eleTag $iNode $jNode $nSpring -nMat $matTag1 ... $matTagN <-lim $dsp> <-orient <$x1 $x2 $x3> $yp1 $yp2 $yp3> <-mass $m>

   .. tab:: Python

      .. code-block:: python

         ops.element('multipleShearSpring', eleTag, iNode, jNode, nSpring, '-mat', matTag, <'-lim', dsp>, <'-orient', <x1, x2, x3>, yp1, yp2, yp3>, <'-mass', m>)

      .. code-block:: python

         ops.element('multipleShearSpring', eleTag, iNode, jNode, nSpring, '-nMat', matTag1, ..., matTagN, <'-lim', dsp>, <'-orient', <x1, x2, x3>, yp1, yp2, yp3>, <'-mass', m>)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $eleTag, |integer|, unique element object tag
   $iNode $jNode, 2 |integer|, end nodes
   $nSpring, |integer|, number of springs
   $matTag, |integer|, tag associated with a previously-defined UniaxialMaterial object used for all of the springs
   $matTag1 ... $matTagN, |listInt|, "tags of the ``$nSpring`` previously-defined UniaxialMaterial objects, one for each spring (instead of ``-mat``)"
   $dsp, |float|, minimum deformation to calculate the equivalent coefficient (see note 1)
   $x1 $x2 $x3, |listFloat|, vector components in global coordinates defining the local x-axis
   $yp1 $yp2 $yp3, |listFloat|, vector components in global coordinates defining a vector that lies in the local x-y plane of the element
   $m, |float|, element mass

.. figure:: figures/MultipleShearSpring/MultipleShearSpring_Model.png
   :align: center
   :width: 400px
   :figclass: align-center

   MultipleShearSpring element model

.. note::

   #. If ``$dsp`` is positive and the shear deformation of the MSS exceeds ``$dsp``, the element calculates an equivalent coefficient to adjust the force and stiffness of the MSS. The adjusted force and stiffness of the MSS reproduce the behavior of the previously defined uniaxial material under monotonic loading in every direction. If ``$dsp`` is zero, the element does not calculate the equivalent coefficient.

   #. The element requires ``-ndm 3 -ndf 6``.

   #. Valid queries to the multipleShearSpring element when creating an :ref:`elementRecorder` are ``force`` (or ``globalForce``), ``localForce``, ``basicForce``, ``localDisplacement``, and ``basicDeformation`` (or ``basicDisplacement``).

.. admonition:: Example

   MSS element with 16 springs, all using material 1.

   1. **Tcl Code**

   .. code-block:: tcl

      element multipleShearSpring 1 1 2 16 -mat 1

   2. **Python Code**

   .. code-block:: python

      ops.element('multipleShearSpring', 1, 1, 2, 16, '-mat', 1)

Code Developed by: Ken Ishii and Masaru Kikuchi.

.. [WadaHirose1989] Wada, A. and Hirose, K. (1989). "Building Frames Subjected to 2D Earthquake Motion." Seismic Engineering: Research and Practice, American Society of Civil Engineers, 388-397.
