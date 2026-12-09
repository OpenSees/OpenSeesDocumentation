.. _section:

section Command
***************

.. tabs::

   .. tab:: Tcl

      .. function:: section $secType $secTag $arg1 ...

   .. tab:: Python

      .. code-block:: python

         ops.section(secType, secTag, *args)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $secType, |string|, the section type
   $secTag, |integer|, unique section tag
   $arg1 ..., |list|, arguments that depend on the section type

The following subsections contain information about each section type and its arguments:

.. toctree::
   :maxdepth: 1

   section/FiberSection
   section/ElasticSection
   section/NDFiberSection
   section/WideFlangeSection
   section/RCSection
   section/RCCircularSection
   section/ParallelSection
   section/SectionAggregator
   section/FatigueSection
   section/UniaxialSection
   section/ElasticMembranePlateSection
   section/PlateFiberSection
   section/LayeredShell
   section/BidirectionalSection
   section/Isolator2springSection
   section/ReinforcedConcreteLayeredMembraneSection
   section/LayeredMembraneSection
   section/ASDCoupledHinge3D
   section/PipeSection


.. rubric:: Discussion

This command is used to construct a SectionForceDeformation object, a section, which gives the relationship between the stress resultants (forces) and the generalized deformations at a sample point of a beam-column element, or a point of a shell or membrane element. Given the section deformations, e.g. the axial strain and curvatures, the section returns the stress resultants, e.g. the axial force and moments, and the section tangent stiffness.

**Beam-column sections** are used by the beam-column elements, e.g. the :ref:`forceBeamColumn` and :ref:`dispBeamColumn` elements, through a :ref:`beamIntegration`, which places a section at each integration point. Their response components are identified by the codes **P** (axial force), **Mz** and **My** (moments about the local z and y axes), **Vy** and **Vz** (shears) and **T** (torsion).

.. csv-table:: Beam-Column Sections
   :header: "Section", "Description"
   :widths: 25, 60

   :ref:`Fiber <FiberSection>`, "fibers of uniaxial materials, defined with the fiber, patch and layer commands"
   :ref:`Elastic <ElasticSection>`, "linear-elastic, with optional shear deformation"
   :ref:`NDFiber <NDFiberSection>`, "fibers of nD materials: axial-shear(-torsion) interaction"
   :ref:`WFSection2d <WideFlangeSection>`, "fiber section of a wide-flange steel section"
   :ref:`RCSection2d <RCSection>`, "fiber section of a rectangular reinforced concrete section"
   :ref:`RCCircularSection <RCCircularSection>`, "fiber section of a circular reinforced concrete section"
   :ref:`Aggregator <SectionAggregator>`, "uniaxial materials for individual response components, added to a base section"
   :ref:`Uniaxial <UniaxialSection>`, "a single response component given by a uniaxial material"
   :ref:`Parallel <ParallelSection>`, "two or more sections in parallel"
   :ref:`Bidirectional <BidirectionalSection>`, "coupled elastoplastic response in two components"
   :ref:`Isolator2spring <Isolator2springSection>`, "two-spring model of elastomeric bearings"
   :ref:`ASDCoupledHinge3D <ASDCoupledHinge3D>`, "lumped plasticity hinge with P-M-M interaction"
   :ref:`Pipe <PipeSection>`, "circular pipe, for the pipe elements (Python only)"

**Shell and membrane sections** are used by shell and membrane elements, e.g. ShellMITC4 and ShellDKGQ, and give the membrane forces and plate moments for the membrane strains and plate curvatures.

.. csv-table:: Shell and Membrane Sections
   :header: "Section", "Description"
   :widths: 25, 60

   :ref:`ElasticMembranePlateSection <ElasticMembranePlateSection>`, "linear-elastic membrane and plate bending"
   :ref:`PlateFiber <PlateFiberSection>`, "integration of an nD material through the thickness"
   :ref:`LayeredShell <LayeredShell>`, "layers of nD materials through the thickness, e.g. reinforced concrete walls"
   :ref:`LayeredMembraneSection <LayeredMembraneSection>`, "layers of nD materials, membrane only"
   :ref:`ReinforcedConcreteLayeredMembraneSection <ReinforcedConcreteLayeredMembraneSection>`, "reinforced concrete layers, membrane only"

.. note::

   #. The section tag must be unique among the sections. Sections, uniaxial materials and nD materials have separate tags.
   #. A section must be defined before the elements, or beam integrations, that use it. Each element, or integration point, gets its own copy.
   #. The element recorder responses of any section are **force** and **deformation**. Some sections respond to others, documented on their pages. For the response of a fiber, e.g. **stressStrain**, and for the section location **sectionX**, see the Element recorder.

Code Developed by: |fmk|
