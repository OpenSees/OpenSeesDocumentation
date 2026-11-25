.. _linearTR:

Linear Transformation
*********************

This command constructs a linear coordinate transformation (LinearCrdTransf) object. The basic deformations are linear functions of the nodal displacements and equilibrium is written in the undeformed configuration: there is no geometric nonlinearity and no geometric stiffness. It is the right choice for small-displacement analysis, linear or material-nonlinear. Because the local coordinate system and joint offsets are defined here in the same way for all transformations, this page is also the reference for those definitions.

.. tabs::

   .. tab:: Tcl

      .. function:: geomTransf Linear $transfTag <-jntOffset $dXi $dYi $dXj $dYj>

      .. function:: geomTransf Linear $transfTag $vecxzX $vecxzY $vecxzZ <-jntOffset $dXi $dYi $dZi $dXj $dYj $dZj>

      (first form for 2D models, second for 3D models)

   .. tab:: Python

      .. code-block:: python

         ops.geomTransf('Linear', transfTag)                          # 2D
         ops.geomTransf('Linear', transfTag, vecxzX, vecxzY, vecxzZ)  # 3D
         # optional: '-jntOffset', dXi, dYi, (dZi,) dXj, dYj, (dZj)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $transfTag, |integer|, integer tag identifying the transformation
   $vecxzX $vecxzY $vecxzZ, |float|, "components, in global coordinates, of vecxz: a vector lying in the local x-z plane of the element. Required in 3D only. See :ref:`previous <geomTransf>`.""
   $dXi $dYi $dZi, |float|, "rigid joint offset from node i to element end i, in global coordinates (optional)"
   $dXj $dYj $dZj, |float|, "rigid joint offset from node j to element end j, in global coordinates (optional)"



What It Does
============

The nodal displacements are rotated into the local system and the rigid-body modes are removed linearly. In 2D,

.. math::

   u_b = u_{x,j} - u_{x,i}, \qquad
   \theta_{b,i} = \theta_i - \frac{u_{y,j} - u_{y,i}}{L}, \qquad
   \theta_{b,j} = \theta_j - \frac{u_{y,j} - u_{y,i}}{L},

with local displacement components and undeformed length :math:`L`. 3D is analogous, with bending about both local axes plus twist. Forces and stiffness are transformed back with the same constant matrix, so no geometric stiffness is produced. In particular the axial force has no effect on lateral stiffness (no P-Δ); use :ref:`PDelta <PDeltaTR>` or a corotational transformation when that matters.

Element loads (``eleLoad``) are applied in the local frame. Initial displacements present at the nodes when the element is created are treated as stress free.


Example
=======

For the two elements in the figures above (global Y vertical):

.. tabs::

   .. tab:: Tcl

      .. code-block:: tcl

         # element 1 (column along +Y): vecxz = -Z
         geomTransf Linear 1  0 0 -1

         # element 2 (beam along +X): vecxz = +Y
         geomTransf Linear 2  0 1 0

         # element 1 with a rigid offset at its top (end j), offset below the joint by $offset
         geomTransf Linear 3  0 0 -1  -jntOffset 0.0 0.0 0.0  0.0 [expr -$offset] 0.0

   .. tab:: Python

      .. code-block:: python

         # element 1 (column along +Y): vecxz = -Z
         ops.geomTransf('Linear', 1, 0, 0, -1)

         # element 2 (beam along +X): vecxz = +Y
         ops.geomTransf('Linear', 2, 0, 1, 0)

         # element 1 with a rigid offset at its top (end j)
         ops.geomTransf('Linear', 3, 0, 0, -1, '-jntOffset', 0.0, 0.0, 0.0, 0.0, -offset, 0.0)


| Code Developed by: Remo Magalhaes de Souza

