.. _RCSection:

RCSection2d Section
*******************

.. tabs::

   .. tab:: Tcl

      .. function:: section RCSection2d $secTag $coreTag $coverTag $steelTag $h $b $cover $Atop $Abottom $Aside $nfcore $nfcover $nfs

   .. tab:: Python

      .. code-block:: python

         ops.section('RCSection2d', secTag, coreTag, coverTag, steelTag, h, b, cover, Atop, Abottom, Aside, nfcore, nfcover, nfs)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $secTag, |integer|, unique section tag
   $coreTag, |integer|, tag of the uniaxial material of the concrete core
   $coverTag, |integer|, tag of the uniaxial material of the concrete cover
   $steelTag, |integer|, tag of the uniaxial material of the reinforcing steel
   $h, |float|, depth of the section
   $b, |float|, width of the section
   $cover, |float|, "cover thickness, to the center of the bars"
   $Atop, |float|, total area of the top reinforcement
   $Abottom, |float|, total area of the bottom reinforcement
   $Aside, |float|, area of the reinforcement on the intermediate (side) layers
   $nfcore, |integer|, number of fibers through the depth of the core
   $nfcover, |integer|, number of fibers through the depth of each cover region
   $nfs, |integer|, "number of bars in the top and bottom rows; nfs - 2 bars are placed in the side rows"


.. rubric:: Discussion

This command is used to construct a 2D fiber section for a rectangular reinforced concrete section, by discretizing the concrete core, the cover and the reinforcement into fibers. It is a convenient alternative to defining the fibers with :ref:`patch <patchCommand>` and :ref:`layer <layerCommand>` commands in a :ref:`Fiber <FiberSection>` section.

.. note::

   #. The section is for 2D models only.

.. admonition:: Example:

   The following example defines a 24 x 18 in. section, in kip and inch units, with 4.0 in.\ :sup:`2` of top and bottom reinforcement.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            section RCSection2d 1 1 2 3 24.0 18.0 1.5 4.0 4.0 0.0 10 2 4

      .. tab:: Python

         .. code-block:: python

            ops.section('RCSection2d', 1, 1, 2, 3, 24.0, 18.0, 1.5, 4.0, 4.0, 0.0, 10, 2, 4)

Code Developed by: |mhs|
