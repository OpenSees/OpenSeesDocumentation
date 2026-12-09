.. _SSPbrickUP:

SSPbrickUP Element
^^^^^^^^^^^^^^^^^^

This command is used to construct a SSPbrickUP element object. The SSPbrickUP element is an extension of the :ref:`SSPbrick` element for use in dynamic three-dimensional analysis of fluid saturated porous media. A mixed displacement-pressure (u-p) formulation is used, based upon the work of Biot as extended by [ZienkiewiczShiomi1984]_. Use with ``-ndm 3 -ndf 4``: degrees of freedom 1 to 3 are the solid displacements and degree of freedom 4 is the pore pressure.

The physical stabilization necessary to allow for reduced integration incorporates an enhanced assumed strain field, resulting in an element which is free from volumetric and shear locking. The elimination of shear locking results in greater coarse mesh accuracy in bending dominated problems, and the elimination of volumetric locking improves accuracy in nearly-incompressible problems. Analysis times are generally faster than corresponding full integration elements.

Equal-order interpolation is used for the displacement and pressure fields, thus the SSPbrickUP element does not inherently pass the inf-sup condition, and is not fully acceptable in the incompressible-impermeable limit (the :ref:`BrickUP` element has the same issue). A stabilizing parameter, ``$alpha``, is employed to permit the use of equal-order interpolation. When ``$alpha`` is properly defined, the SSPbrickUP element gives results matching those of the :ref:`TwentyEightNodeBrickUP` element at a lower computational cost and with a simpler mesh. The two-dimensional counterpart of this element is the :ref:`SSPquadUP` element, described in [McGannEtAl2012]_.

.. tabs::

   .. tab:: Tcl

      .. function:: element SSPbrickUP $eleTag $node1 $node2 $node3 $node4 $node5 $node6 $node7 $node8 $matTag $fBulk $fDen $k1 $k2 $k3 $void $alpha <$b1 $b2 $b3> <-lumped>

   .. tab:: Python

      .. code-block:: python

         ops.element('SSPbrickUP', eleTag, node1, node2, node3, node4, node5, node6, node7, node8, matTag, fBulk, fDen, k1, k2, k3, void, alpha, <b1, b2, b3>, <'-lumped'>)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $eleTag, |integer|, unique element object tag
   $node1 .. $node8, 8 |integer|, the eight nodes defining the element (same numbering as the :ref:`BrickUP` element; see the figure below)
   $matTag, |integer|, tag of a previously defined nDMaterial
   $fBulk, |float|, bulk modulus of the pore fluid
   $fDen, |float|, mass density of the pore fluid
   $k1 $k2 $k3, |float|, permeability coefficients in the global x- y- and z-directions
   $void, |float|, void ratio
   $alpha, |float|, spatial pressure field stabilization parameter (see below)
   $b1 $b2 $b3, |float|, constant body forces in the global x- y- and z-directions (optional: default = 0.0)
   -lumped, |string|, optional flag to lump the pore pressure (compressibility and stabilization) part of the mass matrix

.. figure:: brick.png
   :align: center
   :figclass: align-center

   SSPbrickUP Element Node Numbering

**Stabilization parameter**

The stabilization parameter ``$alpha`` should be a small number. It can be computed for each element as

.. math::

   \alpha = \frac{h^2}{4 \left( K_s + \frac{4}{3} G_s \right)}

where :math:`h` is the element size, and :math:`K_s` and :math:`G_s` are the bulk and shear moduli of the solid phase. This is the same as the formula given for the :ref:`SSPquadUP` element, since :math:`\rho c^2 = K_s + \frac{4}{3} G_s` for the elastic wave speed :math:`c` of the solid phase.

.. note::

   #. The SSPbrickUP element will only work in dynamic analysis.

   #. For saturated soils, the mass density input into the associated nDMaterial object should be the saturated mass density.

   #. When modeling soil, the body forces input into the SSPbrickUP element should be the components of the gravitational vector, not the unit weight. If an ``eleLoad -type -selfWeight $xFactor $yFactor $zFactor`` is applied to the element in a load pattern, the body forces are instead taken as ``$b1``, ``$b2`` and ``$b3`` scaled by these factors and the load factor.

   #. Fixing the pore pressure degree of freedom (dof 4) at a node is a drainage boundary condition at which zero pore pressure will be maintained throughout the analysis. Leaving the fourth dof free allows pore pressures to build at that node.

   #. Valid queries to the SSPbrickUP element when creating an :ref:`elementRecorder` are ``stress3D6`` and ``strain3D6``, which return the six stress or strain components, and ``mass``, which returns the element mass matrix, plus those of the nDMaterial object assigned to the element (e.g., ``stress``, ``strain``). Material response is recorded at the single integration point located in the center of the element.

   #. The permeabilities can be changed during an analysis with the ``parameter`` and ``updateParameter`` commands using the parameter names ``xPerm``, ``yPerm`` and ``zPerm``. Other parameter names are passed on to the nDMaterial.

   #. The SSPbrickUP element was designed with intentions of duplicating the functionality of the :ref:`BrickUP` element. If an example is found where the SSPbrickUP element cannot do something that works for the BrickUP element, e.g., material updating, please contact the developers listed below so the bug can be fixed.

.. admonition:: Example

   SSPbrickUP element definition with element tag 1, nodes 1 through 8, material tag 1, bulk modulus of water in kPa, mass density of water in Mg/m\ :sup:`3`, permeabilities of 1.0e-3, void ratio of 0.7, alpha of 6.0e-5, and gravitational body forces. Recorders are created for the element stress and strain and for the nodal pore pressures (dof 4).

   1. **Tcl Code**

   .. code-block:: tcl

      element SSPbrickUP 1  1 2 3 4 5 6 7 8  1 2.2e6 1.0 1.0e-3 1.0e-3 1.0e-3 0.7 6.0e-5 0.0 0.0 -9.81

      recorder Element -eleRange 1 $numElem -time -file stress.out stress
      recorder Element -eleRange 1 $numElem -time -file strain.out strain
      recorder Node -nodeRange 1 $numNode -time -file porePressure.out -dof 4 vel

   2. **Python Code**

   .. code-block:: python

      ops.element('SSPbrickUP', 1, 1, 2, 3, 4, 5, 6, 7, 8, 1, 2.2e6, 1.0, 1.0e-3, 1.0e-3, 1.0e-3, 0.7, 6.0e-5, 0.0, 0.0, -9.81)

      ops.recorder('Element', '-eleRange', 1, numElem, '-time', '-file', 'stress.out', 'stress')
      ops.recorder('Element', '-eleRange', 1, numElem, '-time', '-file', 'strain.out', 'strain')
      ops.recorder('Node', '-nodeRange', 1, numNode, '-time', '-file', 'porePressure.out', '-dof', 4, 'vel')

   The pore pressure is recorded with the ``vel`` response because the u-p formulation in OpenSees stores the pore pressure at dof 4 in the nodal velocity vector.

Code Developed by: |chris|, |pedro|, |peter| at University of Washington.

Three-dimensional free-field comparison example
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The example in :doc:`user/examples/UWExamples/freeField3D_UPcomparison <../../../examples/UWExamples/freeField3D_UPcomparison/index>` compares
the free-field response of a three-dimensional soil column modeled using
``SSPbrickUP``, :ref:`brickUP <BrickUP>`, :ref:`TenNodeTetrahedronUP`, and
:ref:`SSPtetUP` elements. A mixed ``SSPbrickUP`` / ``SSPtetUP`` mesh is also
included. The comparisons cover gravity-response profiles and dynamic
displacement and pore-water pressure histories.

.. figure:: ../../../examples/UWExamples/freeField3D_UPcomparison/figures/freeField3D_schematic.png
   :name: SSPbrickUPFreeField3DComparison
   :alt: Three-dimensional layered free-field soil column showing the water table, base motion input, and mid-column and ground-surface comparison locations.
   :width: 800px
   :align: center

   Three-dimensional free-field soil column used for the element comparison.
