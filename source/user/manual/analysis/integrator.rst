.. _integrator:

integrator Command
******************

.. tabs::

   .. tab:: Tcl

      .. function:: integrator $integratorType $arg1 ...

   .. tab:: Python

      .. code-block:: python

         ops.integrator(integratorType, *args)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $integratorType, |string|, the type of integrator
   $arg1 ..., |list|, arguments that depend on the type

The type of integrator depends on whether the analysis is static or transient. The following subsections contain information about each type and its arguments:

Static Integrators:

.. toctree::
   :maxdepth: 1

   integrator/LoadControl
   integrator/DisplacementControl
   integrator/MinimumUnbalancedDisplacementNorm
   integrator/ArcLength

Transient Integrators:

.. toctree::
   :maxdepth: 1

   integrator/Newmark
   integrator/HHT
   integrator/HHTGeneralized
   integrator/HHTExplicit
   integrator/GeneralizedAlpha
   integrator/AlphaOS
   integrator/TRBDF2
   integrator/TRBDF3
   integrator/WilsonTheta
   integrator/Collocation
   integrator/CentralDifference
   integrator/ExplicitDifference
   integrator/ExplicitBathe
   integrator/ExplicitDifferenceStatic

Utility Integrators:

.. toctree::
   :maxdepth: 1

   integrator/gimmeMCK


.. rubric:: Discussion

This command is used to construct the Integrator object. The Integrator object is used to:

#. determine the predictive step for time :math:`t+\Delta t`: :math:`\Delta U` in a static analysis, and :math:`\Delta U`, :math:`\Delta \dot U` and :math:`\Delta \ddot U` in a transient analysis;
#. specify the tangent matrix and residual vector at any iteration, i.e. what constitutes the :math:`\mathbf{A}` matrix and :math:`\mathbf{b}` vector in :math:`\mathbf{A} \mathbf{x} = \mathbf{b}`;
#. determine the corrective step based on the :math:`\mathbf{x}` vector, i.e. given :math:`\mathbf{x}`, what are :math:`\Delta U` in a static analysis, and :math:`\Delta U`, :math:`\Delta \dot U` and :math:`\Delta \ddot U` in a transient analysis.

.. csv-table:: Static Integrators
   :header: "Integrator", "Notes"
   :widths: 25, 60

   :ref:`LoadControl`, "load factor incremented by a fixed (or adaptive) amount; cannot pass a limit point"
   :ref:`DisplacementControl`, "load factor chosen to give a prescribed displacement at one degree-of-freedom; passes limit points"
   :ref:`MinUnbalDispNorm <MinimumUnbalancedDisplacementNorm>`, "load factor chosen to minimize the displacement increment; passes snap-through and snap-back"
   :ref:`ArcLength <ArcLengthControl>`, "load factor and displacements constrained to an arc length; passes snap-through and snap-back"

.. csv-table:: Transient Integrators
   :header: "Integrator", "Notes"
   :widths: 25, 60

   :ref:`Newmark`, "implicit; average acceleration (0.5, 0.25) is unconditionally stable"
   :ref:`HHT <HilberHughesTaylorMethod>`, "implicit; numerical damping of the high modes with second order accuracy"
   :ref:`HHTGeneralized`, "implicit; HHT with separate inertia factor, defined by the spectral radius"
   :ref:`HHTExplicit / HHTGeneralizedExplicit <HHTExplicit>`, "explicit forms of HHT and HHTGeneralized"
   :ref:`GeneralizedAlpha <GeneralizedAlphaMethod>`, "implicit; generalizes HHT, with control of high frequency dissipation"
   :ref:`AlphaOS / AlphaOSGeneralized <AlphaOS>`, "operator-splitting; no iteration, suited to hybrid simulation"
   :ref:`TRBDF2`, "implicit; composite Trapezoidal / Backward Euler scheme"
   :ref:`TRBDF3`, "implicit; composite Trapezoidal / Backward Euler / Houbolt scheme"
   :ref:`WilsonTheta`, "implicit; linear acceleration over an extended step"
   :ref:`Collocation`, "implicit; Newmark over an extended step, includes Newmark and Wilson-theta"
   :ref:`CentralDifference`, "explicit; conditionally stable"
   :ref:`ExplicitDifference`, "explicit; only the mass matrix is formed"
   :ref:`ExplicitBathe`, "explicit; numerical damping, larger stable time step"
   :ref:`ExplicitDifferenceStatic`, "explicit with local non-viscous damping, for dynamic relaxation / pseudo-static analysis"

.. csv-table:: Utility Integrators
   :header: "Integrator", "Notes"
   :widths: 25, 60

   :ref:`GimmeMCK <gimmeMCK>`, "forms a combination of the mass, damping and stiffness matrices, for output with printA"

.. note::

   #. If no integrator has been created when the :ref:`analysis` command is given, a **LoadControl** integrator with a step of 1.0 is used for a static analysis, and a **Newmark** integrator with :math:`\gamma = 0.5, \beta = 0.25` for a transient analysis.
   #. The explicit integrators should be used with the :ref:`LinearAlgorithm` algorithm.

Code Developed by: |fmk|
