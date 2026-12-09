.. _FatigueSection:

FatigueSection
^^^^^^^^^^^^^^

This command is used to construct a FatigueSection wrapper. It wraps an existing section and fails selected response components (dofs) of that section. Once failed, each failed dof keeps a residual of 1e-8 times the current force and 1e-8 times the initial stiffness of the wrapped section, as in the :ref:`Fatigue` wrapper; the other dofs are not reduced. The section can be failed in two ways, both driven from the analysis script:

#. **Default (Coffin-Manson)**: the section accumulates low-cycle fatigue damage with a modified rainflow cycle-counting algorithm, Miner's rule and the Coffin-Manson relationship, as in the :ref:`Fatigue` wrapper, from a deformation that the script passes after each converged step, e.g. the normalized axial deformation of a brace computed from its end nodes (Seki and Simpson 2025).
#. **Manual** (``-manual``): there is no damage counting; the script fails the section directly.

.. function:: section Fatigue $secTag $otherTag <$dof1 $dof2 ...> <-E0 $E0> <-m $m> <-Dmax $Dmax> <-min $min> <-max $max>

.. function:: section Fatigue $secTag $otherTag <$dof1 $dof2 ...> -manual

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $secTag,      |integer|, unique section tag
   $otherTag,    |integer|, tag of a previously-defined section that is wrapped
   $dof1 ...,    |string|,  "(optional) response dofs that fail: ``P``, ``Mz``, ``Vy``, ``My``, ``Vz``, ``T``; each must be a response of the wrapped section; default: all responses of the wrapped section"
   $E0,          |float|,   (optional) normalized deformation range at which one cycle causes failure; default 0.0307
   $m,           |float|,   (optional) slope of the Coffin-Manson curve in log-log space; default -0.481
   $Dmax,        |float|,   "(optional) damage index at failure, between 0 and 1; default 1.0"
   $min,         |float|,   (optional) minimum deformation for failure; default -1e16
   $max,         |float|,   (optional) maximum deformation for failure; default 1e16
   -manual,      |string|,  "(optional) fail the section only through the ``fail`` parameter; cannot be combined with ``-E0``, ``-m``, ``-Dmax``, ``-min`` or ``-max``"

Description
"""""""""""

**Default (Coffin-Manson) mode.** The section does not read nodes or the domain. The script computes a deformation measure after each converged step and passes it to the section through the parameter ``deformation`` with ``updateParameter``. For braces, the normalized axial deformation between the brace end nodes is recommended,

.. math::

   \bar{\delta} = \frac{L - L_0}{k L_0}

where :math:`L` and :math:`L_0` are the current and initial chord length between the two end nodes and :math:`k` is the effective length factor. The rainflow counting and damage accumulation are the same as for the :ref:`Fatigue` wrapper, with the strain replaced by :math:`\bar{\delta}`:

.. math::

   D = \sum_i \frac{n_i}{N_{f,i}} = \sum_i n_i \left( \frac{\bar{\delta}_i}{E_0} \right)^{-1/m}

The section fails when the damage index reaches ``$Dmax`` at a peak of the deformation history. Between peaks (pseudo peak), it fails only while the axial force ``P`` of the wrapped section is positive (tension); this mode therefore needs a wrapped section with a ``P`` response. The section also fails as soon as the deformation reaches ``$min`` or ``$max``.

The parameter must be updated exactly once after each converged step: updating it twice, or skipping a step, changes the counted history. Do not update it after a step that did not converge.

**Manual mode.** With ``-manual``, the script decides when the section fails, e.g. from the distance between two nodes, and sets the parameter ``fail`` to 1 (``True`` in Python). The failure takes effect from the next step.

In both modes the failure is one-way: setting ``fail`` to 0 does not restore the section; only ``reset`` (revertToStart) clears the failure and the damage.

**Parameters.** The parameters are defined on the element:

* ``parameter $pTag element $eleTag deformation`` (or ``fail``) reaches every section of the element.
* ``parameter $pTag element $eleTag section $ip deformation`` (or ``fail``) reaches integration point ``$ip`` only.

.. note::

   * In a force-based element (``forceBeamColumn``), one failed integration point removes the axial force of the whole element; a failed ``Mz`` at one integration point acts as a hinge. In a displacement-based element (``dispBeamColumn``), a failed integration point only loses its integration weight, so all integration points must fail.
   * With no dofs given, every response of the wrapped section fails, including ``T`` of a 3D section. To keep the elastic torsion (``-GJ``) of a 3D fiber section, list ``P Mz My``.
   * The fiber-level :ref:`Fatigue` wrapper checks the stress of each fiber before failing between peaks, so fibers can fail in different steps. FatigueSection checks the axial force of the section and fails the whole section at once. In a buckling brace this can delay the failure by part of a cycle.

Calibrated parameters from Seki and Simpson (2025), for :math:`\bar{\delta}` as defined above:

.. csv-table::
   :header: "Section", "m", "E0"
   :widths: 30, 10, 10

   HSS,                                -0.481, 0.0307
   Wide-flange (strong-axis buckling), -0.378, 0.0490
   Wide-flange (weak-axis buckling),   -0.480, 0.0473

Responses
"""""""""

Valid queries to the section are ``damage`` (damage index, default mode), ``fail`` (1.0 once failed, else 0.0), and ``cyclesAndRange`` (NC1 SR1 NC2 SR2 NC3 SR3, default mode), as for the :ref:`Fatigue` wrapper. Other queries, e.g. ``force``, ``deformation``, ``stiffness`` and ``fiber``, are passed to the wrapped section.

1. **Tcl Code**

.. code-block:: tcl

   # damage and failure flag of integration point 1 of element 2
   recorder Element -file Damage.out -time -ele 2 section 1 damage
   recorder Element -file Fail.out   -time -ele 2 section 1 fail

2. **Python Code**

.. code-block:: python

   ops.recorder('Element', '-file', 'Damage.out', '-time', '-ele', 2, 'section', 1, 'damage')
   ops.recorder('Element', '-file', 'Fail.out', '-time', '-ele', 2, 'section', 1, 'fail')

   # or directly in the analysis loop
   D = ops.eleResponse(2, 'section', 1, 'damage')[0]
   failed = bool(ops.eleResponse(2, 'section', 1, 'fail')[0])

.. admonition:: Example

   A pin-ended HSS brace between nodes 1 and 3 (kip, inch), divided into two force-based subelements with the corotational transformation. All integration points of element 2 use the FatigueSection, and the script passes :math:`\bar{\delta}` after each converged step.

   1. **Tcl Code**

   .. code-block:: tcl

      uniaxialMaterial Steel02 1 60.0 29800.0 0.003 25 0.925 0.15
      section Fiber 1 {
         patch rect 1 4 1  2.625 -3.0    3.0    3.0
         patch rect 1 4 1 -2.625 -3.0    2.625 -2.625
         patch rect 1 4 1 -2.625  2.625  2.625  3.0
         patch rect 1 4 1 -3.0   -3.0   -2.625  3.0
      }
      # no dofs: P and Mz of section 1 fail
      section Fatigue 2 1 -E0 0.0294 -m -0.461

      beamIntegration Lobatto 1 1 5
      beamIntegration Lobatto 2 2 5
      element forceBeamColumn 1 1 2 1 1
      element forceBeamColumn 2 2 3 1 2

      # the deformation parameter reaches all sections of element 2
      parameter 1 element 2 deformation

      # ... load pattern and analysis definition ...

      proc chord {} {
         set dx [expr [nodeCoord 3 1] + [nodeDisp 3 1] - [nodeCoord 1 1] - [nodeDisp 1 1]]
         set dy [expr [nodeCoord 3 2] + [nodeDisp 3 2] - [nodeCoord 1 2] - [nodeDisp 1 2]]
         return [expr sqrt($dx*$dx + $dy*$dy)]
      }

      set L0 [chord]
      set k 1.0
      foreach du $increments {
         integrator DisplacementControl 3 1 $du
         if {[analyze 1] != 0} { break }
         updateParameter 1 [expr ([chord] - $L0)/($k*$L0)]
      }

   2. **Python Code**

   .. code-block:: python

      import numpy as np

      ops.uniaxialMaterial('Steel02', 1, 60.0, 29800.0, 0.003, 25, 0.925, 0.15)
      ops.section('Fiber', 1)
      ops.patch('rect', 1, 4, 1,  2.625, -3.0,    3.0,    3.0)
      ops.patch('rect', 1, 4, 1, -2.625, -3.0,    2.625, -2.625)
      ops.patch('rect', 1, 4, 1, -2.625,  2.625,  2.625,  3.0)
      ops.patch('rect', 1, 4, 1, -3.0,   -3.0,   -2.625,  3.0)
      # no dofs: P and Mz of section 1 fail
      ops.section('Fatigue', 2, 1, '-E0', 0.0294, '-m', -0.461)

      ops.beamIntegration('Lobatto', 1, 1, 5)
      ops.beamIntegration('Lobatto', 2, 2, 5)
      ops.element('forceBeamColumn', 1, 1, 2, 1, 1)
      ops.element('forceBeamColumn', 2, 2, 3, 1, 2)

      # the deformation parameter reaches all sections of element 2
      ops.parameter(1, 'element', 2, 'deformation')

      # ... load pattern and analysis definition ...

      def chord():
          x1 = np.add(ops.nodeCoord(1), ops.nodeDisp(1)[:2])
          x3 = np.add(ops.nodeCoord(3), ops.nodeDisp(3)[:2])
          return np.linalg.norm(x3 - x1)

      L0, k = chord(), 1.0
      for du in increments:
          ops.integrator('DisplacementControl', 3, 1, du)
          if ops.analyze(1) != 0:
              break
          ops.updateParameter(1, (chord() - L0) / (k * L0))

   With ``-manual``, the script fails the section instead:

   .. code-block:: python

      ops.section('Fatigue', 2, 1, 'P', 'Mz', '-manual')
      ops.parameter(2, 'element', 2, 'fail')
      # ... after a converged step, when the script's criterion is met:
      ops.updateParameter(2, True)

   In 3D, use a fiber section with ``-GJ`` and the 3D distance between the end nodes; list ``P Mz My`` to keep the torsion after failure.

References
""""""""""

- Seki, A., and Simpson, B. (2025). "Consistent Estimate of Brace Fatigue Life Using Axial Deformations Evaluated from Nodal Displacements." Journal of Structural Engineering, 151(8), 04025108. https://doi.org/10.1061/JSENDH.STENG-13866
- Uriz, P., and Mahin, S. A. (2008). "Toward Earthquake-Resistant Design of Concentrically Braced Steel-Frame Structures." Pacific Earthquake Engineering Research Center, UC Berkeley.

Code developed by: Akiri Seki, Stanford University
