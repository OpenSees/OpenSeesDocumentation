.. _PDeltaTR:

PDelta Transformation
*********************

This command constructs a P-Delta coordinate transformation (PDeltaCrdTransf) object. It is the :ref:`Linear <linearTR>` transformation plus the second-order effect of the element axial force acting through the relative transverse displacement of its ends (P-Δ). It is the usual choice for second-order (stability) analysis of frames in which displacements and rotations remain small.

.. tabs::

   .. tab:: Tcl

      .. only:: consistent

         .. function:: geomTransf PDelta $transfTag <-jntOffset $dXi $dYi $dXj $dYj> <-consistent>

         .. function:: geomTransf PDelta $transfTag $vecxzX $vecxzY $vecxzZ <-jntOffset $dXi $dYi $dZi $dXj $dYj $dZj> <-consistent>

      .. only:: not consistent

         .. function:: geomTransf PDelta $transfTag <-jntOffset $dXi $dYi $dXj $dYj>

         .. function:: geomTransf PDelta $transfTag $vecxzX $vecxzY $vecxzZ <-jntOffset $dXi $dYi $dZi $dXj $dYj $dZj>

      (first form for 2D models, second for 3D models)

   .. tab:: Python

      .. code-block:: python

         ops.geomTransf('PDelta', transfTag)                          # 2D
         ops.geomTransf('PDelta', transfTag, vecxzX, vecxzY, vecxzZ)  # 3D
         # optional: '-jntOffset', dXi, dYi, (dZi,) dXj, dYj, (dZj)

      .. only:: consistent

         .. code-block:: python

            # optional: '-consistent'

.. only:: consistent

   .. csv-table::
      :header: "Argument", "Type", "Description"
      :widths: 10, 10, 40

      $transfTag, |integer|, integer tag identifying the transformation
      $vecxzX $vecxzY $vecxzZ, |float|, "components of vecxz, a vector in the local x-z plane, in global coordinates. 3D only. See :ref:`previous <geomTransf>`."
      $dXi $dYi $dZi, |float|, "rigid joint offset of element end i, in global coordinates (optional)"
      $dXj $dYj $dZj, |float|, "rigid joint offset of element end j, in global coordinates (optional)"
      -consistent, |string|, "use the consistent (exact, nonsymmetric) tangent; see :ref:`Consistent Tangent <PDeltaTR-consistent>` (optional)"

.. only:: not consistent

   .. csv-table::
      :header: "Argument", "Type", "Description"
      :widths: 10, 10, 40

      $transfTag, |integer|, integer tag identifying the transformation
      $vecxzX $vecxzY $vecxzZ, |float|, "components of vecxz, a vector in the local x-z plane, in global coordinates. 3D only. See :ref:`previous <geomTransf>`."
      $dXi $dYi $dZi, |float|, "rigid joint offset of element end i, in global coordinates (optional)"
      $dXj $dYj $dZj, |float|, "rigid joint offset of element end j, in global coordinates (optional)"

.. note::

   The element coordinate system and joint offsets are defined previously in :ref:`Geometric Transformation <geomTransf>` transformation.


What It Does
============

The basic deformations are computed exactly as in the Linear transformation (small displacements, equilibrium in the undeformed configuration). In addition, with :math:`N` the element axial force (tension positive), :math:`L` its length and :math:`\Delta` the relative transverse displacement of its two ends (local y, and in 3D also local z), the transformation adds

* to the resisting force, the shear pair :math:`\pm N\Delta/L` at the two ends, and
* to the tangent stiffness, the corresponding geometric stiffness

.. math::

   \frac{N}{L}\begin{bmatrix} 1 & -1 \\ -1 & 1 \end{bmatrix}

on the transverse degrees of freedom of the two ends.

The initial stiffness (used e.g. by ``algorithm Newton -initial`` or ``ModifiedNewton -initial``) does not include the P-Δ term.


.. only:: consistent

   .. _PDeltaTR-consistent:

   Consistent Tangent (-consistent)
   ================================

   The resisting force always includes the P-Δ shears :math:`\pm N\Delta/L`, so the converged results are correct with or without this option. The option changes only the **tangent**, that is, how those shears change during an iteration. They change in two ways:

   .. math::

      d\left(\frac{N\Delta}{L}\right) = \underbrace{\frac{N}{L}\,d\Delta}_{\text{drift changes}} + \underbrace{\frac{\Delta}{L}\,dN}_{\text{axial force changes}}

   The first part is the geometric stiffness shown above, which is always included. The second part (the change in the P-Δ shear caused by a change in the axial force) is left out by default, as it always has been in OpenSees and in other analysis programs. This follows the classical P-Δ approach, in which the axial forces are treated as constant when the geometric stiffness is formed (e.g. Wilson and Habibullah, 1987). The tangent is then symmetric but only approximate: it is exact in the undeformed state (:math:`\Delta = 0`), and the error grows with :math:`\Delta/L` (about 2% of the stiffness for a drift of 1-2%). Newton-Raphson converges to the same solution, but only linearly, so it needs more iterations, and with large drift it can fail to converge.

   With ``-consistent`` the second part is included, using the axial row of the element's basic stiffness (so it is also correct for sections with axial-bending coupling, such as fiber sections, and with joint offsets). The tangent is then exact and Newton-Raphson converges quadratically. The converged results are the same with and without the option.

   The extra term makes the tangent **nonsymmetric**: rows of the transverse forces are coupled to the axial displacements, but not the reverse. Use a nonsymmetric solver (``system BandGeneral``, ``UmfPack``, ``SparseGeneral`` or ``Mumps``). The symmetric solvers (the default ``ProfileSPD``, ``BandSPD``, ``SparseSPD``) use only one triangle of the matrix and therefore a wrong tangent.

   The timing scripts ``Timing2D.tcl`` and ``Timing3D.tcl`` in ``SRC/coordTransformation/tests`` compare the two variants. For moment frames at 5% roof drift, ``-consistent`` reduced the Newton iterations per load step from 5.2 to 3.0 (2D, 2000 elements) and from 7.1 to 4.0 (3D, 2000 elements). On a taller 3D frame (5040 elements) the default ``PDelta`` failed to converge and ``-consistent`` needed 4.4 iterations per step. The cost of one iteration is unchanged.


P-Δ and P-δ
===========

Only the drift between the two element ends (P-Δ) is included. The effect of the axial force acting through the curvature of the member between its ends (P-δ) is captured only by dividing each member into several elements.

The table below is for a cantilever column with axial load :math:`P = 0.5 P_{cr}` (Euler load :math:`P_{cr} = \pi^2 EI / 4L^2`) and a small lateral tip load. The exact amplification of the lateral tip displacement is 1.986:

.. csv-table::
   :header: "Elements per column", "Amplification", "Implied buckling load / exact"
   :widths: 20, 20, 30

   1, 1.698, 1.216
   2, 1.893, 1.060
   4, 1.961, 1.020
   8, 1.980, 1.010

With a single element the buckling load is overestimated by 22%. Two elements reduce the error to 6%, four to 2%. The :ref:`Corotational <CorotTR>` transformation gives essentially the same numbers here (to about three digits), so the discretization requirement comes from the element, not the transformation: whatever the transformation, use at least two (preferably four) elements per member when P-δ effects matter.

The :ref:`example <PDeltaTR-example>` below reproduces this table (as does the script ``PDeltaColumn2D.tcl`` in ``SRC/coordTransformation/tests`` of the OpenSees source tree, which also runs Linear and Corotational).


.. _PDeltaTR-example:

Example
=======

**Moment amplification and buckling of a cantilever column.** A cantilever of length :math:`L = 10` and :math:`EI = 10^4` carries an axial compression :math:`P = 0.5 P_{cr}` (Euler load :math:`P_{cr} = \pi^2 EI / 4L^2`). The load is applied first and held constant; a small lateral tip load :math:`H` is then added. The P-Δ effect amplifies the lateral tip displacement over its first-order value :math:`HL^3/3EI`. The exact amplification is

.. math::

   \frac{3(\tan u - u)}{u^3}, \qquad u = \frac{\pi}{2}\sqrt{P/P_{cr}}

The buckling load implied by the computed amplification is :math:`P/(1 - 1/\text{amplification})`. The script analyses the column divided into 1, 2, 4 and 8 elements (one model per pass of the ``foreach`` loop, each starting with ``wipe``) and reproduces the table above.

.. tabs::

   .. tab:: Tcl

      .. code-block:: tcl

            # cantilever column under axial load P = 0.5 Pcr plus a small lateral tip load H,
            # divided into 1, 2, 4 and 8 elements

            set L 10.0;  set E 1.0e4;  set A 100.0;  set I 1.0
            set pi  [expr acos(-1.0)]
            set Pcr [expr $pi*$pi*$E*$I/(4*$L*$L)]    ;# Euler load of a cantilever
            set P   [expr 0.5*$Pcr]
            set H   1.0e-3

            # exact amplification of the lateral tip displacement
            set u [expr $pi/2*sqrt($P/$Pcr)]
            puts [format "exact amplification = %.3f\n" [expr 3*(tan($u)-$u)/pow($u,3)]]
            puts "elements   amplification   implied buckling load / Pcr"

            foreach ne {1 2 4 8} {
                wipe
                model basic -ndm 2 -ndf 3

                for {set i 0} {$i <= $ne} {incr i} {
                    node [expr $i+1] 0.0 [expr $i*$L/$ne]
                }
                fix 1 1 1 1

                geomTransf PDelta 1
                for {set i 1} {$i <= $ne} {incr i} {
                    element elasticBeamColumn $i $i [expr $i+1] $A $E $I 1
                }
                set tip [expr $ne+1]

                # 1) axial load, applied in 10 steps and then held constant
                pattern Plain 1 Linear {
                    load $tip 0.0 [expr -$P] 0.0
                }
                system BandGeneral
                numberer Plain
                constraints Plain
                test NormDispIncr 1.0e-12 20
                algorithm Newton
                integrator LoadControl 0.1
                analysis Static
                analyze 10
                loadConst -time 0.0

                # 2) small lateral load at the tip
                pattern Plain 2 Linear {
                    load $tip $H 0.0 0.0
                }
                integrator LoadControl 1.0
                analyze 1

                # amplification over the first-order displacement H L^3 / 3EI
                set amp [expr [nodeDisp $tip 1]/($H*pow($L,3)/(3*$E*$I))]
                puts [format "%8d   %13.3f   %27.3f" $ne $amp [expr ($P/$Pcr)/(1.0-1.0/$amp)]]
            }

   .. tab:: Python

      .. code-block:: python

            # cantilever column under axial load P = 0.5 Pcr plus a small lateral tip load H,
            # divided into 1, 2, 4 and 8 elements
            import math
            import openseespy.opensees as ops

            L, E, A, I = 10.0, 1.0e4, 100.0, 1.0
            Pcr = math.pi**2*E*I/(4*L**2)            # Euler load of a cantilever
            P = 0.5*Pcr
            H = 1.0e-3

            # exact amplification of the lateral tip displacement
            u = math.pi/2*math.sqrt(P/Pcr)
            print(f"exact amplification = {3*(math.tan(u) - u)/u**3:.3f}\n")
            print("elements   amplification   implied buckling load / Pcr")

            for ne in [1, 2, 4, 8]:
                ops.wipe()
                ops.model('basic', '-ndm', 2, '-ndf', 3)

                for i in range(ne + 1):
                    ops.node(i + 1, 0.0, i*L/ne)
                ops.fix(1, 1, 1, 1)

                ops.geomTransf('PDelta', 1)
                for i in range(1, ne + 1):
                    ops.element('elasticBeamColumn', i, i, i + 1, A, E, I, 1)
                tip = ne + 1

                # 1) axial load, applied in 10 steps and then held constant
                ops.timeSeries('Linear', 1)
                ops.pattern('Plain', 1, 1)
                ops.load(tip, 0.0, -P, 0.0)
                ops.system('BandGeneral')
                ops.numberer('Plain')
                ops.constraints('Plain')
                ops.test('NormDispIncr', 1.0e-12, 20)
                ops.algorithm('Newton')
                ops.integrator('LoadControl', 0.1)
                ops.analysis('Static')
                ops.analyze(10)
                ops.loadConst('-time', 0.0)

                # 2) small lateral load at the tip
                ops.pattern('Plain', 2, 1)
                ops.load(tip, H, 0.0, 0.0)
                ops.integrator('LoadControl', 1.0)
                ops.analyze(1)

                # amplification over the first-order displacement H L^3 / 3EI
                amp = ops.nodeDisp(tip, 1)/(H*L**3/(3*E*I))
                print(f"{ne:8d}   {amp:13.3f}   {(P/Pcr)/(1.0 - 1.0/amp):27.3f}")

Output:

.. code-block:: none

   exact amplification = 1.986

   elements   amplification   implied buckling load / Pcr
          1           1.698                         1.216
          2           1.893                         1.060
          4           1.961                         1.020
          8           1.980                         1.010

Changing the transformation from ``PDelta`` to ``Corotational`` gives essentially the same numbers. Changing it to ``Linear`` gives an amplification of exactly 1, because Linear has no second-order effects (the implied buckling load is then infinite, and the last column is meaningless).

Notes on the script:

* The axial load is applied first and frozen with ``loadConst``, so the lateral load acts on the column already compressed by :math:`P`.
* Only one load step is needed for the lateral load here, because :math:`H` is small and the response is essentially linear about the compressed state.

  .. only:: consistent

     Larger lateral loads need more steps, and then ``-consistent`` reduces the number of Newton iterations (see :ref:`Consistent Tangent <PDeltaTR-consistent>`).

.. only:: consistent

   * ``system BandGeneral`` is a nonsymmetric solver, so the script also works with ``-consistent``.


When to Use It
==============

* Second-order elastic or inelastic analysis of building frames with small drifts, including leaning (gravity) columns.
* Stability checks and moment amplification, where rotations remain small (as a guide, below about 0.1 rad).

Use :ref:`Linear <linearTR>` when second-order effects are negligible. Use a corotational transformation (:ref:`Corotational <CorotTR>`, :ref:`CorotationalBattini <CorotBattiniTR>`) when displacements or rotations are large, e.g. post-buckling, collapse or very flexible members. When the axial force is zero, PDelta gives exactly the Linear result.


Notes
=====

* Torsion has no geometric stiffness term.
* Joint offsets are supported in 2D and 3D.
* Element loads (``eleLoad``) are applied in the initial local frame.
* Initial displacements present at the nodes when the element is created are treated as stress free.


References
==========

#. Wilson, E.L. and Habibullah, A. (1987). "Static and dynamic analysis of multi-story buildings, including P-Delta effects." *Earthquake Spectra*, 3(2), 289-298. https://doi.org/10.1193/1.1585429


| Code Developed by: |rms|

