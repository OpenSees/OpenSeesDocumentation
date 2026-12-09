.. _SSPquadUP:

SSPquadUP Element
^^^^^^^^^^^^^^^^^

This command is used to construct a SSPquadUP element object. The SSPquadUP element is an extension of the :ref:`SSPquad` element for use in dynamic plane strain analysis of fluid saturated porous media. A mixed displacement-pressure (u-p) formulation is used, based upon the work of Biot as extended by [ZienkiewiczShiomi1984]_. Use with ``-ndm 2 -ndf 3``: degrees of freedom 1 and 2 are the solid displacements and degree of freedom 3 is the pore pressure.

The physical stabilization necessary to allow for reduced integration incorporates an assumed strain field in which the volumetric dilation and the shear strain associated with the hourglass modes are zero, resulting in an element which is free from volumetric and shear locking. The elimination of shear locking results in greater coarse mesh accuracy in bending dominated problems, and the elimination of volumetric locking improves accuracy in nearly-incompressible problems. Analysis times are generally faster than corresponding full integration elements.

Equal-order interpolation is used for the displacement and pressure fields, thus the SSPquadUP element does not inherently pass the inf-sup condition, and is not fully acceptable in the incompressible-impermeable limit (the :ref:`FourNodeQuadUP` element has the same issue). A stabilizing parameter, ``$alpha``, is employed to permit the use of equal-order interpolation. The element is described in [McGannEtAl2012]_.

.. tabs::

   .. tab:: Tcl

      .. function:: element SSPquadUP $eleTag $iNode $jNode $kNode $lNode $matTag $thick $fBulk $fDen $k1 $k2 $void $alpha <$b1 $b2> <$Pup $Plow $Pleft $Pright>

   .. tab:: Python

      .. code-block:: python

         ops.element('SSPquadUP', eleTag, iNode, jNode, kNode, lNode, matTag, thick, fBulk, fDen, k1, k2, void, alpha, <b1, b2>, <Pup, Plow, Pleft, Pright>)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $eleTag, |integer|, unique element tag
   $iNode $jNode $kNode $lNode, 4 |integer|, the four nodes defining the element in counterclockwise order
   $matTag, |integer|, tag of a previously defined nDMaterial
   $thick, |float|, thickness of the element in the out-of-plane direction
   $fBulk, |float|, bulk modulus of the pore fluid
   $fDen, |float|, mass density of the pore fluid
   $k1 $k2, |float|, permeability coefficients in the global x- and y-directions
   $void, |float|, void ratio
   $alpha, |float|, spatial pressure field stabilization parameter (see below)
   $b1 $b2, |float|, constant body forces in the global x- and y-directions (optional: default = 0.0)
   $Pup $Plow $Pleft $Pright, |float|, constant surface pressures on the upper (nodes 3-4) lower (nodes 1-2) left (nodes 4-1) and right (nodes 2-3) sides of the element (optional: default = 0.0). If given then ``$b1 $b2`` must also be given.

.. figure:: quad.png
   :align: center
   :figclass: align-center

   SSPquadUP Element Node Numbering

**Stabilization parameter**

The stabilization parameter ``$alpha`` should be a small number. It can be computed for each element as

.. math::

   \alpha = \frac{0.25 \, h^2}{\rho \, c^2}

where :math:`h` is the element size, :math:`c` is the speed of elastic wave propagation in the solid phase, and :math:`\rho` is the mass density of the solid phase.

.. note::

   #. The SSPquadUP element will only work in dynamic analysis.

   #. For saturated soils, the mass density input into the associated nDMaterial object should be the saturated mass density.

   #. When modeling soil, the body forces input into the SSPquadUP element should be the components of the gravitational vector, not the unit weight. If an ``eleLoad -type -selfWeight $xFactor $yFactor`` is applied to the element in a load pattern, the body forces are instead taken as ``$b1`` and ``$b2`` scaled by these factors and the load factor.

   #. Fixing the pore pressure degree of freedom (dof 3) at a node is a drainage boundary condition at which zero pore pressure will be maintained throughout the analysis. Leaving the third dof free allows pore pressures to build at that node.

   #. The surface pressures ``$Pup $Plow $Pleft $Pright`` are applied at all times, independent of any load pattern. A positive value acts in the direction of the outward normal of the side, so a compressive surface load is entered as a negative value.

   #. Valid queries to the SSPquadUP element when creating an :ref:`elementRecorder` are ``stress2D3`` and ``strain2D3``, which return the three in-plane components, plus those of the nDMaterial object assigned to the element (e.g., ``stress``, ``strain``). Material response is recorded at the single integration point located in the center of the element.

   #. The following element parameters can be changed during an analysis with the ``parameter`` and ``updateParameter`` commands: ``hPerm`` and ``vPerm`` (the permeabilities ``$k1`` and ``$k2``), ``b1`` and ``b2``, and ``pressureUpperSide``, ``pressureLowerSide``, ``pressureLeftSide`` and ``pressureRightSide``. Other parameter names are passed on to the nDMaterial.

   #. The SSPquadUP element was designed with intentions of duplicating the functionality of the :ref:`FourNodeQuadUP` element. If an example is found where the SSPquadUP element cannot do something that works for the QuadUP element, e.g., material updating, please contact the developers listed below so the bug can be fixed.

.. admonition:: Example

   SSPquadUP element definition with element tag 1, nodes 1, 2, 3, and 4, material tag 1, unit thickness, bulk modulus of water in kPa, mass density of water in Mg/m\ :sup:`3`, permeabilities of 1.0e-3, void ratio of 0.7, alpha of 6.0e-5, and gravitational body forces. Recorders are created for the element stress and strain and for the nodal pore pressures (dof 3).

   1. **Tcl Code**

   .. code-block:: tcl

      element SSPquadUP 1  1 2 3 4  1 1.0 2.2e6 1.0 1.0e-3 1.0e-3 0.7 6.0e-5 0.0 -9.81

      recorder Element -eleRange 1 $numElem -time -file stress.out stress
      recorder Element -eleRange 1 $numElem -time -file strain.out strain
      recorder Node -nodeRange 1 $numNode -time -file porePressure.out -dof 3 vel

   2. **Python Code**

   .. code-block:: python

      ops.element('SSPquadUP', 1, 1, 2, 3, 4, 1, 1.0, 2.2e6, 1.0, 1.0e-3, 1.0e-3, 0.7, 6.0e-5, 0.0, -9.81)

      ops.recorder('Element', '-eleRange', 1, numElem, '-time', '-file', 'stress.out', 'stress')
      ops.recorder('Element', '-eleRange', 1, numElem, '-time', '-file', 'strain.out', 'strain')
      ops.recorder('Node', '-nodeRange', 1, numNode, '-time', '-file', 'porePressure.out', '-dof', 3, 'vel')

   The pore pressure is recorded with the ``vel`` response because the u-p formulation in OpenSees stores the pore pressure at dof 3 in the nodal velocity vector.

Code Developed by: |chris|, |pedro|, |peter| at University of Washington.

Two-dimensional free-field comparison example
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The example in :doc:`user/examples/UWExamples/freeField2D_UPcomparison <../../../examples/UWExamples/freeField2D_UPcomparison/index>`
compares the plane-strain free-field response of a soil column modeled using
``SSPquadUP`` and :ref:`Tri31UP` elements. The comparisons cover
gravity-response profiles and dynamic displacement and pore-water pressure
histories at mid-column and at the ground surface.

.. figure:: ../../../examples/UWExamples/freeField2D_UPcomparison/figures/freeField2D_schematic.png
   :name: SSPquadUPFreeField2DComparison
   :alt: Two-dimensional layered free-field soil column showing the water table, base motion input, and mid-column and ground-surface comparison locations.
   :width: 800px
   :align: center

   Two-dimensional free-field soil column used for the element comparison.

.. [ZienkiewiczShiomi1984] Zienkiewicz, O.C. and Shiomi, T. (1984). "Dynamic behavior of saturated porous media; the generalized Biot formulation and its numerical solution." International Journal for Numerical Methods in Geomechanics, 8, 71-96.
