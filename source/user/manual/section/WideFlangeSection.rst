.. _WideFlangeSection:

WFSection2d Section
*******************

.. tabs::

   .. tab:: Tcl

      .. function:: section WFSection2d $secTag $matTag $d $tw $bf $tf $nfdw $nftf <$nfbf $nftw> <-GJ $GJ> <-nd $shape> <-warping>

   .. tab:: Python

      .. code-block:: python

         ops.section('WFSection2d', secTag, matTag, d, tw, bf, tf, nfdw, nftf, <nfbf, nftw>, <'-GJ', GJ>, <'-nd', shape>, <'-warping'>)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $secTag, |integer|, unique section tag
   $matTag, |integer|, tag of the uniaxial (or nD) material of all the fibers
   $d, |float|, depth of the section
   $tw, |float|, web thickness
   $bf, |float|, flange width
   $tf, |float|, flange thickness
   $nfdw, |integer|, number of fibers along the depth of the web
   $nftf, |integer|, number of fibers through the thickness of each flange
   $nfbf, |integer|, "number of fibers across the width of each flange (optional: default = 1)"
   $nftw, |integer|, "number of fibers through the thickness of the web (optional: default = 1)"
   $GJ, |float|, "torsional stiffness (3D models, with uniaxial materials)"
   $shape, |float|, "shape factor of the nD fibers, used with -nd"
   -warping, |string|, "include warping (3D models, with -GJ)"


.. rubric:: Discussion

This command is used to construct a fiber section for a wide-flange (I-shaped) steel section, by discretizing the web and flanges into fibers of a single material. It is a convenient alternative to defining the fibers with :ref:`patch <patchCommand>` commands in a :ref:`Fiber <FiberSection>` section.

.. note::

   #. **WSection2d** is another name for this section.
   #. With **-nd**, the fibers use an nD material, and the section includes the shear response of the web.

.. admonition:: Example:

   The following example defines a W14x82-like section, in inch units, with 16 fibers along the web and 2 through each flange.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            section WFSection2d 1 1 14.3 0.51 10.1 0.855 16 2

      .. tab:: Python

         .. code-block:: python

            ops.section('WFSection2d', 1, 1, 14.3, 0.51, 10.1, 0.855, 16, 2)

Code Developed by: |mhs|
