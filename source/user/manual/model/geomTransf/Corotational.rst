.. _CorotTR:

Corotational Transformation
***************************

This command constructs a corotational coordinate transformation (CorotCrdTransf) object. A corotational transformation lets small-strain frame elements be used in large-displacement, large-rotation analysis: the rigid-body motion of each element is followed exactly, while the element itself only sees the (small) deformation relative to its rotated chord.

.. tabs::

   .. tab:: Tcl

      * For a two-dimensional problem:

      .. function:: geomTransf Corotational $transfTag <-jntOffset $dXi $dYi $dXj $dYj>

      * For a three-dimensional problem:

      .. function:: geomTransf Corotational $transfTag $vecxzX $vecxzY $vecxzZ <-jntOffset $dXi $dYi $dZi $dXj $dYj $dZj>

   .. tab:: Python

      .. code-block:: python

         # 2D
         ops.geomTransf('Corotational', transfTag, '-jntOffset', dXi, dYi, dXj, dYj)

         # 3D
         ops.geomTransf('Corotational', transfTag, vecxzX, vecxzY, vecxzZ)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $transfTag, |integer|, integer tag identifying the transformation
   $vecxzX $vecxzY $vecxzZ, |float|, "X, Y and Z components of vecxz, a vector in the local x-z plane, given in global coordinates. Required in 3D only. See :ref:`previous <geomTransf>`."
   $dXi $dYi $dZi, |float|, "rigid joint offset of element end i, in global coordinates (optional; 2D only, see notes)"
   $dXj $dYj $dZj, |float|, "rigid joint offset of element end j, in global coordinates (optional; 2D only, see notes)"

The object that is created depends on the model:

.. csv-table::
   :header: "Model", "Class", "Notes"
   :widths: 15, 25, 40

   "2D, ndf 3", CorotCrdTransf2d, "standard frame elements"
   "2D, ndf 4", CorotCrdTransfWarping2d, "frame elements with a warping degree of freedom (e.g. forceBeamColumnWarping)"
   "3D, ndf 6", CorotCrdTransf3d, "Crisfield (1990) formulation; see :ref:`3D limitations <CorotTR-3d>`"

.. note::

   The element coordinate system and joint offsets are defined previously in :ref:`Geometric Transformation <geomTransf>` transformation.   

   

When to Use It
==============

Use a corotational transformation whenever displacements or rotations are large enough that equilibrium must be satisfied in the deformed configuration: buckling and post-buckling, snap-through, arches, cables, progressive collapse, and very flexible members.

The formulation is exact for the rigid-body motion of each element, but it assumes that the deformation *relative to the rotated chord* is small. Large overall deformation is therefore captured by using enough elements: refine the mesh until the response no longer changes. As a rule of thumb, a rotation of more than about 10-20 degrees between the two ends of a single element suggests the mesh is too coarse.

For small displacements use :ref:`Linear <linearTR>`; for second-order frame analysis with small rotations, :ref:`PDelta <PDeltaTR>` is cheaper.

In **3D**, prefer :ref:`CorotationalBattini <CorotBattiniTR>`, which has an exact consistent tangent, an orthonormal element frame and no 90-degree limit on the element end rotations.


Theory (2D)
===========

Let :math:`L` be the undeformed length and :math:`\theta_0` the initial orientation of the chord. The global end displacements are rotated into the initial local frame, giving :math:`\mathbf{u}_l = [u_1, v_1, \theta_1, u_2, v_2, \theta_2]`. The deformed chord has components

.. math::

   L_x = L + u_2 - u_1, \qquad L_y = v_2 - v_1, \qquad
   L_n = \sqrt{L_x^2 + L_y^2},

and rotates by the angle :math:`\alpha` with :math:`\cos\alpha = L_x/L_n`, :math:`\sin\alpha = L_y/L_n`. Removing this rigid-body rotation gives the basic deformations

.. math::

   u_b = L_n - L, \qquad \theta_{b,1} = \theta_1 - \alpha, \qquad \theta_{b,2} = \theta_2 - \alpha .

The chord angle :math:`\alpha` is tracked continuously from step to step, so an element may rotate through any angle (several full turns if needed).

The local end forces are :math:`\mathbf{p}_l = \mathbf{T}^T \mathbf{q}`, where :math:`\mathbf{q} = [N, M_1, M_2]` are the basic forces and, with :math:`c = \cos\alpha`, :math:`s = \sin\alpha`,

.. math::

   \mathbf{T} =
   \begin{bmatrix}
   -c & -s & 0 & c & s & 0 \\
   -s/L_n & c/L_n & 1 & s/L_n & -c/L_n & 0 \\
   -s/L_n & c/L_n & 0 & s/L_n & -c/L_n & 1
   \end{bmatrix} .

The tangent stiffness is the exact derivative of these forces:

.. math::

   \mathbf{K}_l = \mathbf{T}^T \mathbf{k}_b \mathbf{T}
   + \frac{N}{L_n}\,\mathbf{z}\mathbf{z}^T
   + \frac{M_1 + M_2}{L_n^2}\left(\mathbf{r}\mathbf{z}^T + \mathbf{z}\mathbf{r}^T\right),

with :math:`\mathbf{r} = [-c, -s, 0, c, s, 0]^T` and :math:`\mathbf{z} = [s, -c, 0, -s, c, 0]^T`. The first term is the material stiffness of the element; the other two are the geometric stiffness. Because the tangent is consistent, Newton-Raphson iterations converge quadratically.

Joint offsets in 2D are treated as rigid links whose end displacement is :math:`\mathbf{u}_{end} = \mathbf{u}_{node} + \theta \times \mathbf{d}`, i.e. a small-rotation approximation of the offset.


.. _CorotTR-3d:

Theory and Limitations (3D)
===========================

In 3D each element keeps a nodal triad (rotation matrix) at both ends. Increments of the nodal rotation degrees of freedom are interpreted as spatial spins and composed with the triads using quaternions. A mean triad is formed from the two nodal triads and rotated onto the deformed chord with Crisfield's mid-point procedure to give the element frame. The basic rotations are then obtained from the nodal triads relative to this frame, and the basic forces and tangent are transformed back with the corresponding transformation matrix and geometric stiffness (Crisfield 1990, de Souza 2000).

The implementation has been checked against finite differences, and the coded matrices are the exact derivatives of the kinematics as defined. The formulation itself has the following limitations:

* The element frame from the mid-point procedure is not exactly orthonormal, which introduces small spurious basic rotations when the two nodal triads differ.
* The change of the mean triad is approximated by the average of the nodal spins, so the tangent is not fully consistent once the two nodes rotate relative to each other. Converged results are not affected, but Newton loses quadratic convergence and needs smaller load steps.
* The basic rotations are computed with an ``asin`` form that is only valid up to about 90 degrees per element end; beyond that the element response becomes non-monotonic.
* Rigid joint offsets are not supported in 3D (they are ignored with a warning); :ref:`CorotationalBattini <CorotBattiniTR>` supports them.
* ``getBasicTrialVel`` and ``getBasicTrialAccel`` are not implemented (zero is returned with a warning).

These limitations are removed in :ref:`CorotationalBattini <CorotBattiniTR>`, which is recommended for 3D large-rotation analysis.


Common Notes
============

* Element loads (``eleLoad``) are applied in the initial local frame; they do not rotate with the element and contribute no load stiffness.
* Initial displacements present at the nodes when the element is created are treated as stress free.
* **Use a nonsymmetric solver** (e.g. ``system BandGeneral``, ``UmfPack``, ``SparseGeneral``). The 3D tangent is not symmetric, and near buckling the tangent of any corotational transformation becomes indefinite; symmetric positive-definite solvers such as the default ``ProfileSPD`` and ``BandSPD`` can then converge slowly or fail. See :ref:`Tangent Symmetry and Solvers <CorotBattiniTR-solvers>`.


Examples
========

1. **2D cantilever rolled into a circle.** A cantilever of length 10 and EI = 100, with 10 elements, is loaded by an end moment :math:`M = 2\pi EI/L`. The exact solution is a full circle with the tip back at the support: tip displacement :math:`(-10, 0)` and tip rotation :math:`2\pi`.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            model basic -ndm 2 -ndf 3
            set L 10.0; set E 1.0e4; set A 1.0; set I 1.0e-2; set ne 10
            for {set n 1} {$n <= [expr $ne+1]} {incr n} {
                node $n [expr ($n-1)*$L/$ne] 0.0
            }
            fix 1 1 1 1
            geomTransf Corotational 1
            for {set e 1} {$e <= $ne} {incr e} {
                element elasticBeamColumn $e $e [expr $e+1] $A $E $I 1
            }
            set pi [expr acos(-1.0)]
            pattern Plain 1 Linear {
                load [expr $ne+1] 0. 0. [expr 2*$pi*$E*$I/$L]
            }
            system FullGeneral; numberer Plain; constraints Plain
            test NormDispIncr 1.0e-10 50
            algorithm Newton
            integrator LoadControl [expr 1.0/3.0]
            analysis Static
            analyze 3
            puts [nodeDisp [expr $ne+1]]   ;# -10.0  0.0  6.283185

      .. tab:: Python

         .. code-block:: python

            import openseespy.opensees as ops
            from math import pi

            ops.wipe()
            ops.model('basic', '-ndm', 2, '-ndf', 3)
            L, E, A, I, ne = 10.0, 1.0e4, 1.0, 1.0e-2, 10
            for n in range(1, ne + 2):
                ops.node(n, (n - 1) * L / ne, 0.0)
            ops.fix(1, 1, 1, 1)
            ops.geomTransf('Corotational', 1)
            for e in range(1, ne + 1):
                ops.element('elasticBeamColumn', e, e, e + 1, A, E, I, 1)
            ops.timeSeries('Linear', 1)
            ops.pattern('Plain', 1, 1)
            ops.load(ne + 1, 0.0, 0.0, 2 * pi * E * I / L)
            ops.system('FullGeneral'); ops.numberer('Plain'); ops.constraints('Plain')
            ops.test('NormDispIncr', 1.0e-10, 50)
            ops.algorithm('Newton')
            ops.integrator('LoadControl', 1.0 / 3.0)
            ops.analysis('Static')
            ops.analyze(3)
            print(ops.nodeDisp(ne + 1))   # [-10.0, 0.0, 6.283185...]

   The tip is reached in three load steps with about 10 Newton iterations each.

2. **2D elastica.** A cantilever with a transverse tip load :math:`P` (fixed direction) is a classical large-deflection benchmark. With 10 elements, the tip deflection at :math:`PL^2/EI = 10` is :math:`w/L = 0.8118` against the exact 0.8106, the horizontal shortening is :math:`u/L = 0.5550` (exact 0.5550), and the tip rotation is 1.432 rad (exact 1.430).

3. **3D frame transformations.** As for the :ref:`Linear <linearTR>` transformation, a vecxz vector is given for each orientation:

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            geomTransf Corotational 1  1  0 0 ;# column
            geomTransf Corotational 2  0  0 1 ;# girder

      .. tab:: Python

         .. code-block:: python

            import openseespy.opensees as ops
            ops.geomTransf('Corotational', 1, 1, 0, 0)   # column
            ops.geomTransf('Corotational', 2, 0, 0, 1)   # girder

Test scripts for these and other benchmarks (Rollup2D.tcl, Elastica2D.tcl, Bathe3D.tcl, Rollup3D.tcl, Helix3D.tcl) are in the OpenSees source tree in ``SRC/coordTransformation/tests``.


References
==========

#. Crisfield, M.A. (1990). "A consistent co-rotational formulation for non-linear, three-dimensional, beam-elements." *Computer Methods in Applied Mechanics and Engineering*, 81(2), 131-150.
#. de Souza, R.M. (2000). "Force-based finite element for large displacement inelastic analysis of frames." PhD Dissertation, University of California, Berkeley.
#. Scott, M.H. and Filippou, F.C. (2007). "Response gradients for nonlinear beam-column elements under large displacements." *Journal of Structural Engineering*, 133(2), 155-165.
#. Mattiasson, K. (1981). "Numerical results from large deflection beam and frame problems analysed by means of elliptic integrals." *International Journal for Numerical Methods in Engineering*, 17(1), 145-153.


| Code Developed by: Remo Magalhaes de Souza
