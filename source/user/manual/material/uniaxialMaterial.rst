.. _uniaxialMaterial:

uniaxialMaterial Command
************************

.. tabs::

   .. tab:: Tcl

      .. function:: uniaxialMaterial $matType $matTag $arg1 ...

   .. tab:: Python

      .. code-block:: python

         ops.uniaxialMaterial(matType, matTag, *args)

.. csv-table:: 
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $matType, |string|, the material type
   $matTag, |integer|, unique uniaxial material tag
   $arg1 ..., |list|, arguments that depend on the material type

The following subsections contain information about each material type and its arguments:

 

1. Steel & Reinforcing-Steel Materials

   .. toctree::
      :maxdepth: 1

      uniaxialMaterials/Steel01
      uniaxialMaterials/Steel02
      uniaxialMaterials/Steel4
      uniaxialMaterials/ASDSteel1D
      uniaxialMaterials/ReinforcingSteel
      uniaxialMaterials/DoddRestrepo
      uniaxialMaterials/SteelMPF
      uniaxialMaterials/UVCuniaxial
      uniaxialMaterials/SteelFractureDI
      uniaxialMaterials/DuctileFracture


2. Concrete Materials

   .. toctree::
      :maxdepth: 1

      uniaxialMaterials/Concrete01
      uniaxialMaterials/Concrete02
      uniaxialMaterials/Concrete02IS
      uniaxialMaterials/Concrete04
      uniaxialMaterials/Concrete06
      uniaxialMaterials/Concrete07
      uniaxialMaterials/ConfinedConcrete01
      uniaxialMaterials/ConcreteD
      uniaxialMaterials/ConcreteCM
      uniaxialMaterials/Concrete01WithSITC
      uniaxialMaterials/FRPConfinedConcrete02
      uniaxialMaterials/GPCConcrete01
      uniaxialMaterials/ASDConcrete1D
      uniaxialMaterials/GMG_CyclicReinforcedConcrete
      uniaxialMaterials/CreepShrinkageACI209
      uniaxialMaterials/TDConcrete
      uniaxialMaterials/TDConcreteEXP
      uniaxialMaterials/TDConcreteMC10
      uniaxialMaterials/TDConcreteMC10NL


3. Some Standard Uniaxial Materials

   .. toctree::
      :maxdepth: 1

      uniaxialMaterials/Elastic
      uniaxialMaterials/ElasticPP
      uniaxialMaterials/ElasticPP_Gap
      uniaxialMaterials/ElasticNoTension
      uniaxialMaterials/ElasticBilin
      uniaxialMaterials/ElasticMultiLinear
      uniaxialMaterials/Hardening
      uniaxialMaterials/MultiLinear

4. Generic Multilinear Hysteretic Materials

   .. toctree::
      :maxdepth: 1

      uniaxialMaterials/Hysteretic
      uniaxialMaterials/HystereticSM
      uniaxialMaterials/Pinching4
      uniaxialMaterials/IMKBilin
      uniaxialMaterials/IMKPeakOriented
      uniaxialMaterials/IMKPinching
      uniaxialMaterials/SLModel


5. Wrapper Uniaxial Materials

   .. toctree::
      :maxdepth: 1

      uniaxialMaterials/Fatigue
      uniaxialMaterials/FatigueMember
      uniaxialMaterials/Parallel
      uniaxialMaterials/Series
      uniaxialMaterials/TensionOnly
      uniaxialMaterials/SimpleFracture
      uniaxialMaterials/InitialStrain
      uniaxialMaterials/InitialStress
      uniaxialMaterials/MinMax
      uniaxialMaterials/PathIndependent
      uniaxialMaterials/Damper
      uniaxialMaterials/Penalty
      uniaxialMaterials/Multiplier

6. Other Uniaxial Materials

   .. toctree::
      :maxdepth: 1

      uniaxialMaterials/BoucWenInfill
      uniaxialMaterials/PipeMaterial
      uniaxialMaterials/HystereticPoly
      uniaxialMaterials/HystereticAsym
      uniaxialMaterials/HystereticSmooth
      uniaxialMaterials/DowelType
      uniaxialMaterials/CoulombDamper
      uniaxialMaterials/HertzDamp
      uniaxialMaterials/JankowskiImpact
      uniaxialMaterials/ViscoelasticGap
      uniaxialMaterials/Ratchet
      uniaxialMaterials/FrictionSpringDamper
      uniaxialMaterials/ViscousDamper
      uniaxialMaterials/BoucWen
      uniaxialMaterials/Bond_SP01
      uniaxialMaterials/BARSLIP
      uniaxialMaterials/CastFuse
      uniaxialMaterials/BilinearOilDamper
      uniaxialMaterials/Viscous
      uniaxialMaterials/SelfCentering
      uniaxialMaterials/BWBN
      uniaxialMaterials/Impact
      uniaxialMaterials/HyperbolicGap
      uniaxialMaterials/LimitState
      uniaxialMaterials/PinchingLimitState
      uniaxialMaterials/SAWS
      uniaxialMaterials/EngineeredCementitiousComposites
      uniaxialMaterials/KikuchiAikenHDR
      uniaxialMaterials/KikuchiAikenLRB
      uniaxialMaterials/AxialSp
      uniaxialMaterials/AxialSpHD
      uniaxialMaterials/FlagShape


7. PyTzQz uniaxial materials for p-y, t-z and q-z elements

   .. toctree::
      :maxdepth: 1

      uniaxialMaterials/PySimple1
      uniaxialMaterials/TzSimple1
      uniaxialMaterials/QzSimple1
      uniaxialMaterials/PyLiq1
      uniaxialMaterials/TzLiq1
      uniaxialMaterials/QzLiq1
      uniaxialMaterials/TzSandCPT
      uniaxialMaterials/QbSandCPT
      uniaxialMaterials/PySimple1Gen
      uniaxialMaterials/TzSimple1Gen


.. rubric:: Discussion

This command is used to construct a UniaxialMaterial object, which provides a uniaxial stress-strain, or force-deformation, relationship. Given a strain (deformation), the material returns the stress (force) and the tangent, and it keeps track of its history, e.g. plastic strains, so that its response can be path dependent. The trial state of the material is committed when the analysis step converges.

Uniaxial materials are used by many elements and sections, e.g.:

* the :ref:`truss` and corotTruss elements, where the material relates axial stress and strain;
* the :ref:`zeroLength` and :ref:`twoNodeLink` elements, where each material relates a force and a deformation in one direction;
* fiber sections, where each fiber is a uniaxial material, and the Uniaxial and Aggregator :ref:`sections <section>`, where a uniaxial material gives a section force-deformation relationship, e.g. moment-curvature;
* wrapper materials, e.g. :ref:`Parallel` and :ref:`Series`, which combine other uniaxial materials.

Whether the material relates stress and strain, or force and deformation, depends on where it is used, and its parameters must be given in the corresponding units.

.. note::

   #. The tag must be unique among the uniaxial materials. Uniaxial materials, nD materials and sections have separate tags, so the same tag can be used for, e.g., a uniaxial material and a section.
   #. A material must be defined before the elements or sections that use it. Each element, section or fiber gets its own copy of the material, so the same tag can be used by any number of them.
   #. A material can be tested on its own, without a model, with the :ref:`material testing commands <matTestCommands>`, e.g. **testUniaxialMaterial**, **setStrain** and **getStress**. In the classic Tcl interpreter of versions up to 3.8.0, these commands are not available.

.. admonition:: Example 1: Truss Materials

   The following example defines an elastic material with tag **1**, and a :ref:`Steel01 <steel01>` material with tag **2**, yield stress **60.0**, modulus **29000.0** and strain hardening ratio **0.02**, used by two truss elements.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            uniaxialMaterial Elastic 1 3000.0
            uniaxialMaterial Steel01 2 60.0 29000.0 0.02

            element truss 1 1 3 10.0 1
            element truss 2 2 3 5.0 2

      .. tab:: Python

         .. code-block:: python

            ops.uniaxialMaterial('Elastic', 1, 3000.0)
            ops.uniaxialMaterial('Steel01', 2, 60.0, 29000.0, 0.02)

            ops.element('truss', 1, 1, 3, 10.0, 1)
            ops.element('truss', 2, 2, 3, 5.0, 2)

.. admonition:: Example 2: Testing a Material

   The following example applies a strain history to the Steel01 material, and prints the stress and tangent at each strain.

   .. tabs::

      .. tab:: Python

         .. code-block:: python

            ops.uniaxialMaterial('Steel01', 2, 60.0, 29000.0, 0.02)
            ops.testUniaxialMaterial(2)

            for strain in [0.001, 0.002, 0.004, 0.0, -0.004]:
                ops.setStrain(strain)
                print(strain, ops.getStress(), ops.getTangent())

Code Developed by: |fmk|
