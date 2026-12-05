.. _geomTransf:

geomTransf Command
******************

.. tabs::

   .. tab:: Tcl

      .. function:: geomTransf $transfType $tag <$vecxzX $vecxzY $vecxzZ> <-jntOffset ...>

   .. tab:: Python

      .. code-block:: python

         ops.geomTransf(transfType, transfTag, *transfArgs)
         ops.geomTransf(transfType, transfTag, vecxzX, vecXzY, vecxzZ, *transfArgs)		      	 

   The type of transformation created, and the additional arguments required, depend on ``transfType`` and the spatial dimension of the mesh, with 3D meshes requiring the components of the XZ vector. The transformation is assigned to elements by its unique ``tag``. Elements that share a transformation tag each receive their own copy, so one transformation can be used for any number of elements with the same orientation.
		    
The following are the commands to create a geometric trsansformation for use by frame elements:

.. toctree::
   :maxdepth: 1

   geomTransf/Linear
   geomTransf/PDelta
   geomTransf/Corotational
   geomTransf/CorotationalBattini

.. rubric:: Background

Frame (beam-column) elements in OpenSees are formulated in a **basic system**: a simply supported element with no rigid-body motion. The element computes its forces and stiffness only in terms of a small set of **basic deformations**. The geometric transformation (CrdTransf) object connects this basic system to the global degrees of freedom of the element's two nodes. It

* computes the basic deformations from the global nodal displacements (removing the rigid-body motion of the element), and
* transforms the basic forces and basic stiffness back into global nodal forces and a global tangent stiffness.

The transformation is therefore where **geometric nonlinearity** enters a frame model. The element (with its sections and materials) handles material nonlinearity; the transformation decides whether equilibrium is written in the undeformed or the deformed configuration.

   
Choosing a Transformation
-------------------------

.. csv-table::
   :header: "Type", "Equilibrium in", "Use for", "Notes"
   :widths: 15, 20, 35, 30

   :ref:`Linear <linearTR>`, "undeformed configuration", "small displacements; linear and most material-nonlinear analyses", "cheapest; no geometric stiffness"
   :ref:`PDelta <PDeltaTR>`, "undeformed configuration plus P-Δ term", "frames and columns where axial load acting through lateral drift matters (sway, stability)", "adds the geometric stiffness of the axial force for chord rotation (P-Δ). Member curvature effects (P-δ) are captured only by using several elements per member. Rotations must remain small."
   :ref:`Corotational <CorotTR>`, "deformed configuration", "large displacements and rotations: buckling and post-buckling, arches, collapse", "rigid-body motion of each element is treated exactly; deformation within each element must remain small, so use a sufficiently fine mesh"
   :ref:`CorotationalBattini <CorotBattiniTR>`, "deformed configuration", "3D large-rotation problems", "symmetric element frame, exact rotation logarithm and consistent tangent; recommended over Corotational in 3D"


Practical Guidance
------------------

* **Small displacements, code-type analysis:** use ``Linear``.
* **Second-order (stability, P-Δ) analysis of frames:** use ``PDelta``, with at least two elements per column if member (P-δ) effects matter.

  .. only:: consistent

     Add ``-consistent`` (with a nonsymmetric solver) for fewer Newton iterations, especially at large drift.

* **Large displacements or rotations:** use a corotational transformation. A corotational formulation is exact for the rigid-body motion of each element but assumes that the deformation relative to the rotated element chord is small. Refine the mesh until the response converges; as a rule of thumb, a rotation of more than about 10-20 degrees between the two ends of a single element suggests the mesh is too coarse.
* **3D large rotations:** prefer ``CorotationalBattini``. The original 3D ``Corotational`` uses an approximate (non-orthogonal) element frame and a linearization that is not fully consistent, so Newton converges more slowly and the analysis can fail when element end rotations become large.
* Element loads (``eleLoad``) are applied in the initial local frame by all of the transformations listed here.
* **Solver:** with a corotational transformation use a nonsymmetric solver (``system BandGeneral``, ``UmfPack``, ``SparseGeneral``, or ``Mumps`` in unsymmetric mode). The default ``ProfileSPD`` and ``BandSPD`` assume a symmetric positive-definite tangent, which corotational transformations do not provide in general (see :ref:`Tangent Symmetry and Solvers <CorotBattiniTR-solvers>`).

  .. only:: consistent

     The same applies to ``PDelta`` with the ``-consistent`` option (see :ref:`Consistent Tangent <PDeltaTR-consistent>`).

   
Basic System
------------

.. csv-table::
   :header: "Model", "Basic deformations", "Basic forces"
   :widths: 10, 40, 40

   "2D (ndf 3)", "axial deformation; rotations at end i and end j relative to the chord", "axial force N; end moments Mi, Mj"
   "3D (ndf 6)", "axial deformation; end rotations about local z (i, j); end rotations about local y (i, j); twist", "N; Mz,i Mz,j; My,i My,j; torque T"

The chord is the line joining the two element ends (after any joint offsets). The end shear forces are not basic quantities; they follow from equilibrium of the element.


.. _geomTransfLocalSystem:

Local Coordinate System
=======================

The local coordinate system is defined in the same way by every transformation.

* The local **x** axis points from end i to end j of the element.
* The user-supplied vector **vecxz** lies in the local x-z plane. Only its direction matters, and it must not be parallel to the local x axis.
* The local **y** axis is :math:`\mathbf{y} = \mathbf{v}_{xz} \times \mathbf{x}`, normalised.
* The local **z** axis is :math:`\mathbf{z} = \mathbf{x} \times \mathbf{y}`.

The section is attached to the element so that the section y-z axes coincide with the element's local y-z axes. For a section defined with :math:`I_z` about its z axis (bending in the local x-y plane), the orientation chosen through vecxz therefore decides which way the member bends about its strong axis.

**2D models:** the local x and y axes lie in the global X-Y plane and the local z axis is the global Z axis (out of the plane), so :math:`\mathbf{y} = \mathbf{Z} \times \mathbf{x}`. For example, an element along +X has local y = +Y; an element along +Y (a column) has local y = −X. vecxz is not given in 2D.

**Choosing vecxz in 3D:**

.. csv-table::
   :header: "Model", "Member", "Typical vecxz", "Result"
   :widths: 15, 20, 20, 45

   "Z vertical", "beams (horizontal)", "(0, 0, 1)", "local z vertical, local y horizontal"
   "Z vertical", "columns (vertical)", "(1, 0, 0) or (0, 1, 0)", "(0, 0, 1) is parallel to the column and is not allowed"
   "Y vertical", "beams (horizontal)", "(0, 1, 0)", "local z vertical, local y horizontal"
   "Y vertical", "columns (vertical)", "(1, 0, 0) or (0, 0, 1)", "(0, 1, 0) is parallel to the column and is not allowed"

For columns, the two typical choices differ by a 90 degree rotation of the section about the column axis; choose the one that places the section's strong axis in the intended direction.

.. figure:: geomTransf/figures/ElementOrientation.png
   :align: center
   :width: 400px

   Element orientation (global Y vertical).

.. figure:: geomTransf/figures/ElementVectors.png
   :align: center
   :width: 400px

   vecxz and the local x-z plane for the two elements. Element 1 (column along +Y) uses vecxz = (0, 0, -1); element 2 (beam along +X) uses vecxz = (0, 1, 0).

.. figure:: geomTransf/figures/ElementCrossSection.png
   :align: center
   :width: 400px

   Element cross sections in their local y-z axes.


.. _geomTransfJointOffsets:

Rigid Joint Offsets
===================

The optional ``-jntOffset`` vectors give, in global coordinates, the position of each element end relative to its node, for example to account for the finite size of beam-column joints. The segment between node and element end is rigid: element-end displacements follow from the nodal displacement and rotation, and element-end forces are transferred to the node together with the moment they produce about it. The element length and local axes are computed between the offset ends.

.. figure:: geomTransf/figures/RigidElementOffsets.gif
   :align: center
   :width: 600px

   Rigid element offsets.

Joint offsets are supported by Linear and PDelta (2D and 3D), by Corotational in 2D, and by CorotationalBattini, which treats them as rigid links that rotate with the node (exact for large rotations). The 3D Corotational transformation ignores them (with a warning).


.. _geomTransf-cost:

Computational Cost
------------------

The cost of an analysis with a given transformation is the cost of one Newton iteration (forming the element tangents and resisting forces, assembling, and solving the equations) times the number of iterations. A geometrically nonlinear transformation is more expensive per iteration, but in practice the number of iterations matters as much, and it depends on how consistent the tangent is and on the conditioning of the stiffness matrix.

The tables below were produced by the scripts ``Timing2D.tcl`` and ``Timing3D.tcl`` in ``SRC/coordTransformation/tests`` of the OpenSees source tree, on one machine (so only the ratios matter). Two models with about the same number of ``elasticBeamColumn`` elements, all of length 1, are loaded in 10 steps with Newton-Raphson and a nonsymmetric solver:

* **Frame:** a moment frame (2D: 3 bays; 3D: 2 x 1 bays) with every member split into elements of length 1, under gravity loads and lateral floor loads scaled to give a roof drift of 5% of the height in the Linear analysis.
* **Column:** a single long cantilever loaded by an end moment that bends it into a quarter circle in 2D, or through 45 degrees plus a small out-of-plane force in 3D. This is a large-rotation problem, so only the corotational results are physically meaningful. The other columns show the cost and conditioning effects.

Each entry gives the total time in seconds, the time per iteration in ms, and the number of iterations per load step.

.. only:: consistent

   .. csv-table:: 2D, 5000 elements
      :header: "Transformation", "Frame: total (s)", "ms / iteration", "iterations / step", "Column: total (s)", "ms / iteration", "iterations / step"
      :widths: 22, 13, 13, 13, 13, 13, 13

      Linear, 0.084, 4.2, 2.0, 0.056, 1.4, 4.0
      PDelta, 0.227, 3.8, 6.0, 0.062, 1.5, 4.0
      PDelta -consistent, 0.155, 3.9, 4.0, 0.068, 1.5, 4.4
      Corotational, 0.176, 4.4, 4.0, 0.240, 2.1, 11.3

.. only:: not consistent

   .. csv-table:: 2D, 5000 elements
      :header: "Transformation", "Frame: total (s)", "ms / iteration", "iterations / step", "Column: total (s)", "ms / iteration", "iterations / step"
      :widths: 22, 13, 13, 13, 13, 13, 13

      Linear, 0.084, 4.2, 2.0, 0.056, 1.4, 4.0
      PDelta, 0.227, 3.8, 6.0, 0.062, 1.5, 4.0
      Corotational, 0.176, 4.4, 4.0, 0.240, 2.1, 11.3

.. only:: consistent

   .. csv-table:: 3D, 5040 (frame) and 5000 (column) elements
      :header: "Transformation", "Frame: total (s)", "ms / iteration", "iterations / step", "Column: total (s)", "ms / iteration", "iterations / step"
      :widths: 22, 13, 13, 13, 13, 13, 13

      Linear, 0.42, 20.9, 2.0, 0.162, 4.1, 4.0
      PDelta, "did not converge", , , 0.164, 4.1, 4.0
      PDelta -consistent, 0.93, 21.1, 4.4, 0.165, 4.1, 4.0
      Corotational, 2.09, 29.4, 7.1, 0.822, 8.7, 9.4
      CorotationalBattini, 2.12, 29.8, 7.1, 0.731, 7.8, 9.4
      CorotationalBattini -jntOffset, 2.16, 30.8, 7.0, 0.826, 8.7, 9.5

.. only:: not consistent

   .. csv-table:: 3D, 5040 (frame) and 5000 (column) elements
      :header: "Transformation", "Frame: total (s)", "ms / iteration", "iterations / step", "Column: total (s)", "ms / iteration", "iterations / step"
      :widths: 22, 13, 13, 13, 13, 13, 13

      Linear, 0.42, 20.9, 2.0, 0.162, 4.1, 4.0
      PDelta, "did not converge", , , 0.164, 4.1, 4.0
      Corotational, 2.09, 29.4, 7.1, 0.822, 8.7, 9.4
      CorotationalBattini, 2.12, 29.8, 7.1, 0.731, 7.8, 9.4
      CorotationalBattini -jntOffset, 2.16, 30.8, 7.0, 0.826, 8.7, 9.5

Observations:

* **Cost per iteration.** In the frames most of the time per iteration goes into solving the equations, so all transformations cost about the same (within about 15% in 2D and 50% in 3D). The column's matrix is narrow and cheap to solve, so the transformation's own cost shows more clearly: a corotational transformation costs about 1.5 (2D) to 2 (3D) times as much per iteration as Linear. In 3D, ``CorotationalBattini`` is about 10% cheaper per iteration than ``Corotational`` with elastic elements and 20% cheaper with ``forceBeamColumn`` elements (13.1 vs 16.5 ms). Joint offsets add about 10%.

.. only:: consistent

   * **Iterations.** Differences in the number of iterations matter more than differences in cost per iteration. The default ``PDelta`` tangent is not consistent (see :ref:`Consistent Tangent <PDeltaTR-consistent>`), so in the frames it needs 50% to 80% more iterations than ``PDelta -consistent``, and at 5% drift it failed to converge on the tall 3D frame. With ``-consistent`` it is the cheapest of the nonlinear options for these frames.

.. only:: not consistent

   * **Iterations.** Differences in the number of iterations matter more than differences in cost per iteration. The ``PDelta`` tangent leaves out the change of the P-Δ shears caused by changes in the axial forces, so it is not exact: in the 2D frame it needed 6.0 iterations per step (Corotational 4.0), and at 5% drift it failed to converge on the tall 3D frame.

* **Conditioning.** Even the linear problem (Linear) needs 2 iterations per step in the frames (one solve plus one convergence check) but 4 in the column. The condition number of the stiffness matrix is roughly the ratio of its largest stiffness (the axial stiffness :math:`EA/l` of one short element) to its smallest (the bending stiffness of the whole structure, about :math:`3EI/L^3` for a cantilever of length :math:`L = n\,l`). For the column it therefore grows like :math:`n^4`: about :math:`5\times10^{14}` for 2000 elements, close to the :math:`10^{16}` limit of double precision, so the solution keeps only a few correct digits and Newton spends iterations removing round-off. With 20000 elements the 2D column analysis does not converge at all. The frame has many members working in parallel and many supports, so it is well conditioned. Very long members divided into many short elements are therefore expensive and numerically sensitive whatever the transformation.
* **Element length.** Very short, stocky elements (length smaller than the section depth) behave like stiff links. They make the matrix poorly conditioned and can make Newton diverge with a corotational transformation.



Code Developed by: |fmk|
Images Developed by: |silvia|
