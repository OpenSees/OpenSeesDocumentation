.. _element:

element Command
***************

.. tabs::

   .. tab:: Tcl

      .. function:: element $eleType $eleTag $node1 $node2 ... $arg1 ...

   .. tab:: Python

      .. code-block:: python

         ops.element(eleType, eleTag, *eleNodes, *args)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $eleType, |string|, the element type
   $eleTag, |integer|, unique element tag
   $node1 $node2 ..., |integerList|, "the element nodes, their number depending on the element type"
   $arg1 ..., |list|, "arguments that depend on the element type, e.g. material, section or transformation tags, and options"

The following subsections contain information about each element type and its arguments:

**Zero-Length Elements**

.. toctree::
   :maxdepth: 1

   elements/zeroLength
   elements/zeroLengthSection
   elements/zeroLengthND
   elements/CoupledZeroLength
   elements/zeroLengthContact
   elements/zeroLengthContactNTS2D
   elements/zeroLengthInterface2D
   elements/zeroLengthImpact3D
   elements/zeroLengthContactASDimplex

**Truss Elements**

.. toctree::
   :maxdepth: 1

   elements/Truss
   elements/CorotationalTruss
   elements/InertiaTruss
   elements/Truss2

**Beam Column Elements**

.. toctree::
   :maxdepth: 1

   elements/elasticBeamColumn
   elements/dispBeamColumn
   elements/forceBeamColumn
   elements/ModElasticBeam
   elements/ElasticBeamColumnElementWithStiffnessModifiers
   elements/ElasticTimoshenkoBeamColumnElement
   elements/BeamWithHingesElement
   elements/gradientInelasticBeamColumn
   elements/FlexureShearInteractionDisplacementBasedBeamColumnElement
   elements/MVLEM
   elements/MVLEM_3D
   elements/SFI_MVLEM_3D
   elements/E_SFI_MVLEM_3D
   elements/dispBeamColumnAsym
   elements/mixedBeamColumnAsym
   elements/E_SFI
   elements/SFI_MVLEM
   elements/Pipe

**Quadrilateral & Shell Elements**

.. toctree::
   :maxdepth: 1

   elements/ASDShellQ4
   elements/Quad
   elements/SSPquad
   elements/Shell
   elements/ShellDKGQ
   elements/ShellNLDKGQ
   elements/ShellNL
   elements/BbarPlaneStrainQuadrilateral
   elements/bbarQuad
   elements/EnhancedStrainQuadrilateral
   elements/MEFI

   
**Triangles**

.. toctree::
   :maxdepth: 1

   elements/Tri31
   elements/ShellDKGT
   elements/ShellDKMT
   elements/ShellNLDKGT
   elements/ASDShellT3

**Bricks**

.. toctree::
   :maxdepth: 1

   elements/stdBrick
   elements/bbarBrick
   elements/SSPbrick
   elements/TwentyNodeBrick

**Tetrahedrons**

.. toctree::
   :maxdepth: 1

   elements/FourNodeTetrahedron
   elements/TenNodeTetrahedron

**Joint Elements**

.. toctree::
   :maxdepth: 1

   elements/BeamColumnJoint
   elements/ElasticTubularJoint
   elements/Joint2D
   elements/Inno3DPnPJoint
   elements/LehighJoint2D

**Link Elements**

.. toctree::
   :maxdepth: 1

   elements/TwoNodeLink

**Bearing Elements**

.. toctree::
   :maxdepth: 1

   elements/ElastomericBearingPlasticity
   elements/ElastomericBearingBouc-Wen
   elements/FlatSliderBearingElement
   elements/SingleFrictionPendulumBearing
   elements/TripleFrictionPendulumBearing
   elements/TripleFrictionPendulum
   elements/MultipleShearSpring
   elements/KikuchiBearing
   elements/YamamotoBiaxialHDR
   elements/ElastomericX
   elements/LeadRubberX
   elements/HDR
   elements/RJWatsonEQSBearing
   elements/FPBearingPTV
   elements/TripleFrictionPendulumX

**U-P Elements (saturated soil)**

.. toctree::
   :maxdepth: 1

   elements/FourNodeQuadUP
   elements/BrickUP
   elements/bbarQuadUP
   elements/bbarBrickUP
   elements/NineFourNodeQuadUP
   elements/TwentyEightNodeBrickUP
   elements/SSPquadUP
   elements/SSPbrickUP
   elements/Tri31UP
   elements/SSPtetUP
   elements/TenNodeTetrahedronUP

**Contact**

.. toctree::
   :maxdepth: 1

   elements/SimpleContact2D
   elements/SimpleContact3D
   elements/BeamContact2D
   elements/BeamContact3D
   elements/BeamEndContact3D

**Cable**

.. toctree::
   :maxdepth: 1

   elements/CatenaryCableElement

**Absorbing Elements**

.. toctree::
   :maxdepth: 1

   elements/PML

**Miscellaneous**

.. toctree::
   :maxdepth: 1

   elements/ShallowFoundationGen
   elements/SurfaceLoad
   elements/VS3D4
   elements/AC3D8
   elements/ASI3D8
   elements/AV3D4
   elements/ASDEmbeddedNodeElement
   elements/ASDAbsorbingBoundary
   elements/RockingBC
   elements/FSIFluidBoundaryElement2D
   elements/FSIFluidElement2D
   elements/FSIInterfaceElement2D
   elements/MasonPan12
   elements/PFEMElements
   elements/SensitivityElements

.. rubric:: Discussion

This command is used to construct an Element object and add it to the Domain. An element connects nodes and gives the resisting forces at those nodes, and its stiffness, damping and mass matrices, for the nodal displacements, velocities and accelerations. Its response is usually given by the materials or sections it is built with:

* **zero-length, truss and link elements** use uniaxial materials (:ref:`uniaxialMaterial`), or sections;
* **beam-column elements** use sections (:ref:`section`), placed at integration points by a :ref:`beamIntegration`, and a coordinate transformation (:ref:`geomTransf`), which also gives the geometric nonlinearity;
* **continuum elements** (quadrilaterals, triangles, bricks, tetrahedra) use nD materials (:ref:`nDMaterial`), with the stress state, e.g. PlaneStrain or PlaneStress, set by the element;
* **shell elements** use plate and shell sections, e.g. :ref:`LayeredShell` or :ref:`PlateFiberSection`;
* **bearing, joint and contact elements** use uniaxial materials, friction models or contact materials, as given on their pages.

.. note::

   #. The nodes, materials, sections, transformations and beam integrations used by an element must be defined before the element. The element takes a copy of each material and section, so one definition may be used by any number of elements.
   #. The number of degrees of freedom of the nodes, set by the **-ndf** option of the :ref:`model` command, must be the one the element expects, e.g. 2 for a quad in 2D, 3 for a beam-column in 2D and 6 in 3D, or 3 for the u-p elements in 2D. Nodes with different numbers of DOFs can be used in one model by changing **-ndf** with the model command between node definitions.
   #. The element tag must be unique among the elements.
   #. Loads applied to an element, e.g. distributed loads on beam-columns or body forces on continuum elements, are given with the **eleLoad** command of a :ref:`pattern`, or by element arguments, as given on each element page.
   #. Rayleigh damping, set with the **rayleigh** command, is included for all elements that support it; some elements, e.g. zeroLength and truss, include it only with the **-doRayleigh** option. A :ref:`damping` object may be assigned to some elements with the **-damp** option.
   #. The responses that can be recorded with the element recorder, e.g. **force**, **localForce**, **section ...**, **material ...**, are given on each element page.

Code Developed by: |fmk|
