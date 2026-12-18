.. _nDMaterial:

nDMaterial Command
******************

.. tabs::

   .. tab:: Tcl

      .. function:: nDMaterial $matType $matTag $arg1 ...

   .. tab:: Python

      .. code-block:: python

         ops.nDMaterial(matType, matTag, *args)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $matType, |string|, the material type
   $matTag, |integer|, unique nD material tag
   $arg1 ..., |list|, arguments that depend on the material type

The following subsections contain information about each material type and its arguments:

**Elastic and Plasticity Models**

.. toctree::
   :maxdepth: 1

   ndMaterials/ElasticIsotropic
   ndMaterials/ElasticOrthotropic
   ndMaterials/TimberHoffman3D
   ndMaterials/J2Plasticity
   ndMaterials/DruckerPrager
   ndMaterials/Orthotropic
   ndMaterials/J2BeamFiber
   ndMaterials/UVCmultiaxial

**Soil Models**

.. toctree::
   :maxdepth: 1

   ndMaterials/ManzariDafalias
   ndMaterials/BoundingCamClay
   ndMaterials/PM4Sand
   ndMaterials/PM4Silt
   ndMaterials/SAniSandMS
   ndMaterials/J2CyclicBoundingSurface
   ndMaterials/PressureIndependentMultiYield
   ndMaterials/PressureDependentMultiYield
   ndMaterials/PressureDependentMultiYield02
   ndMaterials/PressureDependentMultiYield03
   ndMaterials/FluidSolidPorous
   ndMaterials/MultiaxialCyclicPlasticity
   ndMaterials/StressDensity
   ndMaterials/CycLiqCP
   ndMaterials/CycLiqCPSP

**Concrete and Reinforced Concrete Models**

.. toctree::
   :maxdepth: 1

   ndMaterials/ASDConcrete3D
   ndMaterials/OrthotropicRAConcrete
   ndMaterials/SmearedSteelDoubleLayer
   ndMaterials/FAM_CS
   ndMaterials/FSAM
   ndMaterials/PlasticDamageConcretePlaneStress
   ndMaterials/PlateRebar

**General and Wrapper Materials**

.. toctree::
   :maxdepth: 1

   ndMaterials/ASDPlasticMaterial3D
   ndMaterials/PlaneStress
   ndMaterials/PlaneStrain
   ndMaterials/PlateFiber
   ndMaterials/BeamFiber
   ndMaterials/PlateFromPlaneStress
   ndMaterials/Series3D
   ndMaterials/Parallel3D
   ndMaterials/InitStrain
   ndMaterials/InitStress
   ndMaterials/InitialStateAnalysisWrapper
   ndMaterials/ContactMaterial
   ndMaterials/AcousticMedium

**Testing nD Materials**

.. toctree::
   :maxdepth: 1

   ndMaterials/NDTest


.. rubric:: Discussion

This command is used to construct an NDMaterial object, which gives the multi-dimensional stress-strain relationship at a point of a continuum element (e.g. quad, brick, tetrahedron), of a shell or membrane section (through a section), or of a fiber of an NDFiber section. Given the strains, the material returns the stresses and the tangent, and keeps track of its history.

An element does not use the material object defined by the command directly: it asks the material for a copy of the appropriate type, i.e. stress state, which depends on the element:

.. csv-table::
   :header: "Type", "Used by", "Stress and strain components"
   :widths: 20, 35, 40

   ThreeDimensional, "brick, tetrahedron and other 3D solid elements", ":math:`\sigma_{11}, \sigma_{22}, \sigma_{33}, \sigma_{12}, \sigma_{23}, \sigma_{31}`"
   PlaneStrain, "2D plane strain solid elements (e.g. quad with PlaneStrain)", ":math:`\sigma_{11}, \sigma_{22}, \sigma_{12}`, with :math:`\varepsilon_{33} = 0`"
   PlaneStress, "2D plane stress elements (e.g. quad with PlaneStress), membrane sections", ":math:`\sigma_{11}, \sigma_{22}, \sigma_{12}`, with :math:`\sigma_{33} = 0`"
   AxiSymmetric, "axisymmetric elements", ":math:`\sigma_{rr}, \sigma_{zz}, \sigma_{\theta\theta}, \sigma_{rz}`"
   PlateFiber, "plate and shell sections (PlateFiber, LayeredShell)", ":math:`\sigma_{11}, \sigma_{22}, \sigma_{12}, \sigma_{23}, \sigma_{31}`, with :math:`\sigma_{33} = 0`"
   BeamFiber, "NDFiber sections of beam-column elements", ":math:`\sigma_{11}, \sigma_{12}, \sigma_{31}`, with the other stresses zero"

Not every material provides every type: the types each material supports are given on its page. A three-dimensional material can be used for the other stress states through the wrapper materials :ref:`PlaneStress <PlaneStressMaterial>`, :ref:`PlaneStrain <PlaneStrainMaterial>`, :ref:`PlateFiber <PlateFiberMaterial>` and :ref:`BeamFiber <BeamFiberMaterial>`, and a plane stress material for plate sections through :ref:`PlateFromPlaneStress <PlateFromPlaneStress>`, which condense out the stress components that must be zero.

.. note::

   #. The tag must be unique among the nD materials. nD materials, uniaxial materials and sections have separate tags.
   #. The element recorder responses of any nD material are **stress** and **strain**. Some materials respond to others, documented on their pages.
   #. Several soil materials have an elastic stage, for the application of gravity, and a plastic stage, set with the **updateMaterialStage** command; see the pages of those materials.

Code Developed by: |fmk|
