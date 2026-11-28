.. _RCCircularSection:

RCCircularSection Section
*************************

.. tabs::

   .. tab:: Tcl

      .. function:: section RCCircularSection $secTag $coreTag $coverTag $steelTag $d $cover $As $NringsCore $NringsCover $Nwedges $Nsteel <-GJ $GJ | -torsion $matTag>

   .. tab:: Python

      .. code-block:: python

         ops.section('RCCircularSection', secTag, coreTag, coverTag, steelTag, d, cover, As, NringsCore, NringsCover, Nwedges, Nsteel, <'-GJ', GJ | '-torsion', matTag>)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $secTag, |integer|, unique section tag
   $coreTag, |integer|, tag of the uniaxial material of the concrete core
   $coverTag, |integer|, tag of the uniaxial material of the concrete cover
   $steelTag, |integer|, tag of the uniaxial material of the reinforcing bars
   $d, |float|, "diameter of the section"
   $cover, |float|, "cover thickness, to the center of the bars"
   $As, |float|, area of each reinforcing bar
   $NringsCore $NringsCover, |integer|, "number of rings of fibers in the core and the cover"
   $Nwedges, |integer|, number of wedges of fibers around the circumference
   $Nsteel, |integer|, "number of reinforcing bars, equally spaced"
   -GJ $GJ, |float|, "linear-elastic torsional stiffness (3D)"
   -torsion $matTag, |integer|, "tag of a uniaxial material for the torsional response (3D)"


.. rubric:: Discussion

This command is used to construct a fiber section for a circular reinforced concrete section, by discretizing the core, the cover and the reinforcing bars into fibers. It is a convenient alternative to defining the fibers with :ref:`patch circ <patchCommand>` and :ref:`layer circ <layerCommand>` commands in a :ref:`Fiber <FiberSection>` section.

.. note::

   #. **$d** is the diameter of the section, not its radius.
   #. In 3D, either **-GJ** or **-torsion** is required.

.. admonition:: Example:

   The following example defines a 3D section for a 36 in. diameter column, in kip and inch units, with 12 bars of 1.0 in.\ :sup:`2`.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            section RCCircularSection 1 1 2 3 36.0 2.0 1.0 8 2 12 12 -GJ 1.0e10

      .. tab:: Python

         .. code-block:: python

            ops.section('RCCircularSection', 1, 1, 2, 3, 36.0, 2.0, 1.0, 8, 2, 12, 12, '-GJ', 1.0e10)

Code Developed by: |mhs|
