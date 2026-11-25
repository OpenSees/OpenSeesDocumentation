.. _CorotBattiniTR:

CorotationalBattini Transformation
**********************************

This command constructs a 3D corotational coordinate transformation (Corot3DBattini) object in which the corotated element frame is defined as in Battini & Pacoste (2002). Like the :ref:`Corotational <CorotTR>` transformation it lets small-strain frame elements be used in large-displacement, large-rotation analysis, but it has an orthonormal element frame that does not depend on the element node order, an exact rotation logarithm, and an exact consistent tangent. It is the recommended corotational transformation for 3D models.

.. tabs::

   .. tab:: Tcl

      .. function:: geomTransf CorotationalBattini $transfTag $vecxzX $vecxzY $vecxzZ <-jntOffset $dXi $dYi $dZi $dXj $dYj $dZj> <-symmetric>

   .. tab:: Python

      .. code-block:: python

         osp.geomTransf('CorotationalBattini', transfTag, vecxzX, vecxzY, vecxzZ)
         osp.geomTransf('CorotationalBattini', transfTag, vecxzX, vecxzY, vecxzZ, '-symmetric')
         osp.geomTransf('CorotationalBattini', transfTag, vecxzX, vecxzY, vecxzZ, '-jntOffset', dXi, dYi, dZi, dXj, dYj, dZj)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $transfTag, |integer|, integer tag identifying the transformation
   $vecxzX $vecxzY $vecxzZ, |float|, "X, Y and Z components of vecxz, a vector in the local x-z plane, given in global coordinates. Required in 3D only. See :ref:`previous <geomTransf>`."
   $dXi $dYi $dZi, |float|, "rigid joint offset from node i to element end i, in global coordinates (optional; see :ref:`Rigid Joint Offsets <CorotBattiniTR-offsets>`)"
   $dXj $dYj $dZj, |float|, "rigid joint offset from node j to element end j, in global coordinates (optional)"
   -symmetric, |string|, "optional: return the symmetric part :math:`(\mathbf{K}+\mathbf{K}^T)/2` of the tangent so that symmetric solvers can be used (see :ref:`Tangent Symmetry and Solvers <CorotBattiniTR-solvers>`)"

.. note::

   * Available for 3D models with 6 degrees of freedom per node (``-ndm 3 -ndf 6``).
   * The element coordinate system and joint offsets are defined previously in :ref:`Geometric Transformation <geomTransf>` transformation.        


When to Use It
==============

Use it for 3D analyses with large displacements or rotations: buckling and post-buckling, lateral-torsional buckling, arches, spatial frames and towers undergoing large deformation, progressive collapse.

As with any corotational transformation, the rigid-body motion of each element is exact but the deformation relative to the element frame must remain moderate, so use enough elements and refine the mesh until the response converges.

Compared with the 3D :ref:`Corotational <CorotTR>` transformation:

.. csv-table::
   :header: "", "Corotational (3D)", "CorotationalBattini"
   :widths: 30, 35, 35

   "Element frame", "Crisfield mid-point triad; not exactly orthonormal", "orthonormal; built from the chord and the mean of the nodal y-axes"
   "Depends on element node order", "slightly", "no (identical results with i and j swapped)"
   "Local rotations", "asin form, valid to about 90 degrees per element end", "rotation logarithm, valid to 180 degrees"
   "Tangent", "approximate once the nodes rotate relative to each other", "exact (consistent); quadratic Newton convergence"
   "getBasicTrialVel / Accel", "not implemented (zero)", "B v (exact) / B a (dB/dt v term neglected)"


Theory
======

**Nodal rotations.** Each element keeps the rotation matrices (triads) :math:`\mathbf{R}_I` and :math:`\mathbf{R}_J` of its two nodes, initialised to the local axes :math:`\mathbf{R}_0`. Increments of the nodal rotation degrees of freedom are interpreted as spatial spins :math:`\Delta\boldsymbol{\omega}` and applied as :math:`\mathbf{R} \leftarrow \exp(\widehat{\Delta\boldsymbol{\omega}})\,\mathbf{R}` (stored as unit quaternions).

**Element frame.** With :math:`\mathbf{x}_I, \mathbf{x}_J` the current nodal positions,

.. math::

   \mathbf{e}_1 = \frac{\mathbf{x}_J - \mathbf{x}_I}{L_n}, \qquad
   \mathbf{q} = \tfrac{1}{2}\left(\mathbf{R}_I \mathbf{y}_0 + \mathbf{R}_J \mathbf{y}_0\right), \qquad
   \mathbf{e}_3 = \frac{\mathbf{e}_1 \times \mathbf{q}}{\lVert \mathbf{e}_1 \times \mathbf{q} \rVert}, \qquad
   \mathbf{e}_2 = \mathbf{e}_3 \times \mathbf{e}_1,

where :math:`L_n` is the deformed length and :math:`\mathbf{y}_0` the initial local y axis. :math:`\mathbf{E} = [\mathbf{e}_1\ \mathbf{e}_2\ \mathbf{e}_3]` is orthonormal and symmetric in the two nodes because :math:`\mathbf{q}` is the average of the two nodal y-axes.

This is the local frame of Battini (2002, Eqs. 4.25-4.28), introduced there as a new definition of the local frame for the 3D co-rotational beam elements of Pacoste & Eriksson (1997); because the auxiliary vector :math:`\mathbf{q}` is the average of the two nodal y-axes, the frame, and therefore the results, do not depend on the element node order. The local rotations :math:`\boldsymbol{\theta}_i = \log(\mathbf{E}^T\mathbf{R}_i)` and the use of spatial spins for the rotation increments also follow Battini (2002, Eqs. 4.30-4.31). The overall approach, in which the element is formulated in a local frame and its rigid-body motion is removed by a change of variables, is the element-independent co-rotational formulation of Rankin and co-workers (e.g. Nour-Omid & Rankin 1991).

**Basic deformations.** The local nodal rotations are the rotation vectors (logarithms) of the nodal triads relative to the element frame,

.. math::

   \boldsymbol{\theta}_I = \log\left(\mathbf{E}^T\mathbf{R}_I\right), \qquad
   \boldsymbol{\theta}_J = \log\left(\mathbf{E}^T\mathbf{R}_J\right),

and the basic deformations are

.. math::

   \mathbf{u}_b = \left[\, L_n - L,\ \ \theta_{I,z},\ \theta_{J,z},\ \ \theta_{I,y},\ \theta_{J,y},\ \ \theta_{J,x} - \theta_{I,x} \,\right].

**Forces and tangent.** With :math:`\mathbf{B} = \partial \mathbf{u}_b / \partial \mathbf{u}` (12 global degrees of freedom, rotations as spins), the global resisting force and tangent are

.. math::

   \mathbf{p} = \mathbf{B}^T \mathbf{q}, \qquad
   \mathbf{K} = \mathbf{B}^T \mathbf{k}_b \mathbf{B} + \mathbf{K}_g, \qquad
   \mathbf{K}_g = \left.\frac{\partial\left(\mathbf{B}^T\mathbf{q}\right)}{\partial \mathbf{u}}\right|_{\mathbf{q}\ \text{fixed}} .

:math:`\mathbf{B}` combines the spin of the element frame,

.. math::

   \delta\boldsymbol{\varepsilon} = \mathbf{e}_1 \times \delta\mathbf{e}_1 + \omega_1 \mathbf{e}_1, \qquad
   \omega_1 = \frac{\mathbf{e}_3\cdot\delta\mathbf{q} - (\mathbf{q}\cdot\mathbf{e}_1)(\mathbf{e}_3\cdot\delta\mathbf{e}_1)}{\mathbf{q}\cdot\mathbf{e}_2},

with the inverse tangent of the exponential map, :math:`\delta\boldsymbol{\theta}_i = \mathbf{J}^{-1}(\boldsymbol{\theta}_i)\,\mathbf{E}^T(\delta\boldsymbol{\omega}_i - \delta\boldsymbol{\varepsilon})`. The geometric stiffness :math:`\mathbf{K}_g` is computed analytically from directional derivatives of these expressions. This consistent tangent was derived for this implementation rather than taken from the formulas of the references; it has been verified against finite differences of the resisting force to about :math:`10^{-10}` for local rotations above 2 rad.


.. _CorotBattiniTR-offsets:

Rigid Joint Offsets
===================

Joint offsets are given, as for all transformations, as vectors in global coordinates from each node to the corresponding element end. In ``CorotationalBattini`` they are treated as rigid links that **rotate with their node** (Battini 2002, Section 4.2.4): the current offset is :math:`\mathbf{v} = \mathbf{R}_g\mathbf{v}_o`, where :math:`\mathbf{v}_o` is the input offset and :math:`\mathbf{R}_g` the rotation of the node since the start of the analysis. The element frame, basic deformations and tangent are formed at the element ends, and transformed to the nodes with

.. math::

   \delta\mathbf{u}_{end} = \delta\mathbf{u}_{node} - \mathbf{v}\times\delta\boldsymbol{\omega}_{node}, \qquad
   \mathbf{p}_{node} = \mathbf{A}^T\mathbf{p}_{end}, \qquad
   \mathbf{K}_{node} = \mathbf{A}^T\mathbf{K}_{end}\mathbf{A} + \mathbf{K}_{off},

where the moment at each node gains :math:`\mathbf{v}\times\mathbf{f}_{end}` and :math:`\mathbf{K}_{off}` adds :math:`\mathbf{v}\mathbf{f}^T - (\mathbf{v}\cdot\mathbf{f})\mathbf{I}` to the rotational block of each node (:math:`\mathbf{f}` the end force). This treatment is exact for large rotations, unlike the small-rotation offsets of the 2D transformations. The tangent with offsets has been verified against finite differences (to about :math:`10^{-10}`), and results match the ``Corotational03`` transformation of xara with the same offsets to all printed digits for tip rotations above 2 rad (test script ``Offsets3D.tcl``). For small loads the results coincide with :ref:`Linear <linearTR>` using the same offsets.

.. _CorotBattiniTR-solvers:

Tangent Symmetry and Solvers
============================

The consistent tangent is **not symmetric** in general: the nodal rotation increments are spatial spins, and the geometric stiffness for such variables is symmetric only at equilibrium and only when no concentrated moments are applied (Battini 2002, remark after Eq. 4.94). The original 3D :ref:`Corotational <CorotTR>` tangent is not symmetric either. A symmetric solver, including the default ``ProfileSPD`` (used when no ``system`` command is given) and ``BandSPD``, only reads one triangle of the matrix; with a corotational transformation this can slow convergence considerably or make the analysis fail. In addition, near buckling the geometric stiffness makes the tangent indefinite, which SPD (Cholesky-type) solvers cannot handle even for a symmetric matrix.

**Use a nonsymmetric solver**, e.g. ``system BandGeneral``, ``system UmfPack``, ``system SparseGeneral``, or ``system Mumps`` in unsymmetric mode.

With ``-symmetric`` the tangent is replaced by its symmetric part. Following Nour-Omid & Rankin (1991) this keeps quadratic convergence when no concentrated moments are applied, but convergence becomes linear when they are, and it does not remove the indefiniteness near buckling. Iterations per load step for the test problems in ``SRC/coordTransformation/tests``:

.. csv-table::
   :header: "Problem", "Option", "BandGeneral", "ProfileSPD", "BandSPD"
   :widths: 25, 15, 20, 20, 20

   "Bathe bend (tip force, 3 steps)", "default", "8 8 8", "13 8 8", "diverges"
   "", "-symmetric", "8 8 8", "8 8 8", "8 8 8"
   "Helix (end moment + force, 1 step)", "default", "8", "27", "27"
   "", "-symmetric", "30", "30", "30"
   "Roll-up (end moment, full circle, 10 steps)", "default", "8 per step", "diverges at step 10", "diverges at step 3"
   "", "-symmetric", "8 per step", "diverges at step 10", "diverges at step 5"

The default (nonsymmetric) tangent with a nonsymmetric solver is the most robust choice; ``-symmetric`` is useful mainly for force-loaded models that must use a symmetric solver.


Limitations
===========

* Element loads (``eleLoad``) are applied in the initial local frame; they do not rotate with the element and contribute no load stiffness.
* The element frame is undefined if the mean nodal y-axis becomes parallel to the element chord (about 90 degrees of rotation of both ends about the local z axis within one element); the analysis step then fails with an error message. Refine the mesh.
* ``getBasicTrialAccel`` returns :math:`\mathbf{B}\mathbf{a}`, neglecting the :math:`\dot{\mathbf{B}}\mathbf{v}` term.
* Response sensitivity (DDM) is not implemented.
* Initial displacements present at the nodes when the element is created are treated as stress free.


Examples
========

The examples are benchmark problems from Perez & Filippou (2024): the Bathe & Bolourchi curved cantilever (their Table 8) and an adaptation of their end-moment cantilever (Section 4.2.1). That paper studies geometric transformations of geometrically exact rod elements and does not treat the Battini frame; the problems are used here because reference solutions are available. With elastic Euler-Bernoulli elements, ``CorotationalBattini`` reproduces the results of the ``Corotational03`` transformation in xara.

1. **Bathe and Bolourchi 45-degree bend.** A cantilever curved in the x-z plane (radius 100, 45 degrees, 8 elements, unit square section, E = 1e7) is loaded at the tip by a force of 600 normal to its plane.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            model basic -ndm 3 -ndf 6
            set ne 8; set R 100.0; set pi [expr acos(-1.0)]
            for {set n 1} {$n <= [expr $ne+1]} {incr n} {
                set a [expr ($n-1)*$pi/4.0/$ne]
                node $n [expr $R*sin($a)] 0.0 [expr $R*(1-cos($a))]
            }
            fix 1 1 1 1 1 1 1
            set E 1.0e7; set G 0.5e7; set A 1.0
            set I [expr 1.0/12.0]; set J [expr 2*$I*0.8436]
            geomTransf CorotationalBattini 1 0 1 0
            for {set e 1} {$e <= $ne} {incr e} {
                element elasticBeamColumn $e $e [expr $e+1] $A $E $G $J $I $I 1
            }
            pattern Plain 1 Linear {
                load [expr $ne+1] 0. 600. 0. 0. 0. 0.
            }
            system FullGeneral; numberer Plain; constraints Plain
            test NormDispIncr 1.0e-10 50
            algorithm Newton
            integrator LoadControl 1.0
            analysis Static
            analyze 1
            puts [nodeDisp [expr $ne+1]]   ;# -23.78  53.65  -13.70 ...

      .. tab:: Python

         .. code-block:: python

            import openseespy.opensees as ops
            from math import pi, sin, cos

            ops.wipe()
            ops.model('basic', '-ndm', 3, '-ndf', 6)
            ne, R = 8, 100.0
            for n in range(1, ne + 2):
                a = (n - 1) * pi / 4.0 / ne
                ops.node(n, R * sin(a), 0.0, R * (1 - cos(a)))
            ops.fix(1, 1, 1, 1, 1, 1, 1)
            E, G, A = 1.0e7, 0.5e7, 1.0
            I = 1.0 / 12.0
            J = 2 * I * 0.8436
            ops.geomTransf('CorotationalBattini', 1, 0, 1, 0)
            for e in range(1, ne + 1):
                ops.element('elasticBeamColumn', e, e, e + 1, A, E, G, J, I, I, 1)
            ops.timeSeries('Linear', 1)
            ops.pattern('Plain', 1, 1)
            ops.load(ne + 1, 0.0, 600.0, 0.0, 0.0, 0.0, 0.0)
            ops.system('FullGeneral'); ops.numberer('Plain'); ops.constraints('Plain')
            ops.test('NormDispIncr', 1.0e-10, 50)
            ops.algorithm('Newton')
            ops.integrator('LoadControl', 1.0)
            ops.analysis('Static')
            ops.analyze(1)
            print(ops.nodeDisp(ne + 1))   # [-23.78, 53.65, -13.70, ...]

   The full load is applied in a single step and converges in 12 iterations, with tip displacement (-23.78, 53.65, -13.70). The result is identical when the node order of every element is reversed. The original 3D ``Corotational`` transformation does not converge in one step for this problem (it needs several load steps) and gives a result that changes slightly with node order. The Newton iterations converge quadratically; with the load applied in 3 steps the last displacement-increment norms of the first step are 2.9e-5, 1.5e-7, 2e-14.

2. **Cantilever rolled into a circle.** A cantilever of length 10 (10 elements, EI = 100) under an end moment :math:`2\pi EI/L` rolls into a full circle. With ``CorotationalBattini`` the exact tip position (-10, 0, 0) is reached in 3 load steps; the original ``Corotational`` does not converge with 3 steps and needs about 10.

Test scripts for these and other benchmarks (Bathe3D.tcl, Rollup3D.tcl, Helix3D.tcl, the last from Section 4.3.1 of Perez & Filippou 2024) are in the OpenSees source tree in ``SRC/coordTransformation/tests``.


References
==========

#. Battini, J.-M. and Pacoste, C. (2002). "Co-rotational beam elements with warping effects in instability problems." *Computer Methods in Applied Mechanics and Engineering*, 191(17-18), 1755-1789.
#. Battini, J.-M. (2002). *Co-rotational beam elements in instability problems*. Doctoral thesis, Department of Mechanics, Royal Institute of Technology (KTH), Stockholm.
#. Pacoste, C. and Eriksson, A. (1997). "Beam elements in instability problems." *Computer Methods in Applied Mechanics and Engineering*, 144, 163-197.
#. Perez, C.M. and Filippou, F.C. (2024). "On nonlinear geometric transformations of finite elements." *International Journal for Numerical Methods in Engineering*, 125(17), e7506. https://doi.org/10.1002/nme.7506
#. Nour-Omid, B. and Rankin, C.C. (1991). "Finite rotation analysis and consistent linearization using projectors." *Computer Methods in Applied Mechanics and Engineering*, 93(3), 353-384.
#. Bathe, K.-J. and Bolourchi, S. (1979). "Large displacement analysis of three-dimensional beam structures." *International Journal for Numerical Methods in Engineering*, 14(7), 961-986.


| Code Developed by: |fmk| working with  Claude (Opus 5.5)
