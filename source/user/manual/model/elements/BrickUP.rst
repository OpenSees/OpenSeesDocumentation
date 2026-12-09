.. _BrickUP:

BrickUP Element
^^^^^^^^^^^^^^^

This command constructs an eight-node hexahedral brick element for coupled solid-fluid (u-p) analysis of saturated porous media. Each node has three solid displacement DOFs and one pore-pressure DOF. Use with ``-ndm 3 -ndf 4``.

.. tabs::

   .. tab:: Tcl

      .. function:: element brickUP $eleTag $N1 $N2 $N3 $N4 $N5 $N6 $N7 $N8 $matTag $bulk $fmass $permX $permY $permZ <$bX $bY $bZ>

   .. tab:: Python

      .. code-block:: python

         ops.element('brickUP', eleTag, N1, N2, N3, N4, N5, N6, N7, N8, matTag, bulk, fmass, permX, permY, permZ, <bX, bY, bZ>)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $eleTag, |integer|, unique element tag
   $N1 $N2 $N3 $N4 $N5 $N6 $N7 $N8, |integer|, eight node tags in standard brick order
   $matTag, |integer|, tag of a previously defined ND material
   $bulk, |float|, combined undrained bulk modulus relating pore pressure and volumetric strain
   $fmass, |float|, fluid mass density
   $permX $permY $permZ, |float|, permeability in x; y; and z directions
   $bX $bY $bZ, |float|, optional body-force components (default 0.0)

.. note::

   1. Record pore pressure at nodes with a :ref:`nodeRecorder` on DOF 4.

   2. Valid :ref:`elementRecorder` queries include ``force`` and ``material $matNum ...``.

.. admonition:: Example

   1. **Tcl Code**

   .. code-block:: tcl

      element brickUP 1 1 2 3 4 5 6 7 8 1 2.2e6 1000.0 1.0e-5 1.0e-5 1.0e-5

   2. **Python Code**

   .. code-block:: python

      element('brickUP', 1, 1, 2, 3, 4, 5, 6, 7, 8, 1, 2.2e6, 1000.0, 1.0e-5, 1.0e-5, 1.0e-5)

Code developed by: Zhaohui Yang, UC San Diego

Three-dimensional free-field comparison example
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The example in :doc:`user/examples/UWExamples/freeField3D_UPcomparison <../../../examples/UWExamples/freeField3D_UPcomparison/index>` compares
the free-field response of a three-dimensional soil column modeled using
:ref:`SSPbrickUP`, ``brickUP``, :ref:`TenNodeTetrahedronUP`, and
:ref:`SSPtetUP` elements. A mixed ``SSPbrickUP`` / ``SSPtetUP`` mesh is also
included. The comparisons cover gravity-response profiles and dynamic
displacement and pore-water pressure histories.

.. figure:: ../../../examples/UWExamples/freeField3D_UPcomparison/figures/freeField3D_schematic.png
   :name: BrickUPFreeField3DComparison
   :alt: Three-dimensional layered free-field soil column showing the water table, base motion input, and mid-column and ground-surface comparison locations.
   :width: 800px
   :align: center

   Three-dimensional free-field soil column used for the element comparison.
