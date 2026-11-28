.. _equalDOF:

equalDOF Command
****************

This command is used to construct a multi-point constraint (MP_Constraint) that makes selected degrees-of-freedom at one node, the constrained node, move exactly the same as the same degrees-of-freedom at another node, the retained node.

.. tabs::

   .. tab:: Tcl

      .. function:: equalDOF $rNodeTag $cNodeTag $dof1 <$dof2 ...>

   .. tab:: Python

      .. code-block:: python

         ops.equalDOF(rNodeTag, cNodeTag, *dofs)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $rNodeTag, |integer|, tag of the retained (primary) node
   $cNodeTag, |integer|, tag of the constrained (secondary) node
   $dof1 $dof2 ..., |listInt|, degrees-of-freedom to be made equal. At least one must be given. Valid values are 1 through **ndf** of the nodes.

.. note::

   #. The response at each listed degree-of-freedom of the constrained node is set equal to the response at the same degree-of-freedom of the retained node, i.e. :math:`U_c = U_r`.
   #. The retained node's degrees-of-freedom stay in the system of equations. Whether the constrained node's degrees-of-freedom do depends on the :ref:`constraints` handler.
   #. Both nodes must exist before the command is issued.

.. rubric:: Typical uses

**equalDOF** is used to make some degrees-of-freedom at two nodes move together while the others stay independent. Most often the two nodes are at the same location but belong to different parts of a model; in some cases they are at different locations, e.g. on the same floor or at the same depth. Common cases are:

* **Piles with p-y springs.** The pile is modeled with frame (beam-column) elements. Each soil spring is a :ref:`zeroLength` element, with a p-y material such as :ref:`PySimple1`, between a fixed node and a second node at the same location as a pile node. **equalDOF** ties the lateral degree-of-freedom of the spring node to that of the pile node, so the spring resists only lateral pile movement. If t-z (shaft friction, :ref:`TzSimple1`) or q-z (end bearing, :ref:`QzSimple1`) springs are also used, the vertical degree-of-freedom is tied in the same way.

* **Shallow foundations on springs.** In a beam on nonlinear Winkler foundation (BNWF) model, the footing is modeled with frame elements and the soil with vertical and horizontal :ref:`zeroLength` springs (e.g. :ref:`QzSimple1`, :ref:`PySimple1`, :ref:`TzSimple1`) distributed along it. As for piles, each spring runs from a fixed node to a spring node, and **equalDOF** ties the spring node to the footing node in the degree-of-freedom the spring represents.

* **Frame elements connected to a soil continuum.** Soil modeled with continuum (solid) elements has only translational degrees-of-freedom at its nodes (**ndf** = 2 in 2d, 3 in 3d), while frame elements for a pile, wall or foundation beam also have rotations (**ndf** = 3 in 2d, 6 in 3d). The two sets of nodes are created with different **ndf** (by changing the :ref:`model` command between them, or with the ``-ndf`` option of the :ref:`node` command). **equalDOF** then ties the translational degrees-of-freedom (**1 2** in 2d, **1 2 3** in 3d) of each frame node to the soil node at the same location. The rotations of the frame nodes are left free.

* **Floor slabs modeled with shell elements.** In a 3d building model the beams and columns are modeled with frame elements and, instead of using :ref:`rigidDiaphragm`, the floor slab is modeled with shell elements, so that its in-plane and out-of-plane flexibility are included. Where the slab mesh has its own nodes at the beam-column joints and along the beams, **equalDOF** ties each slab node to the frame node at the same location. The translations (**1 2 3**) and the two rotations about the horizontal axes (**4 5**) are usually tied. The rotation about the vertical axis (**6**) is often left free, since the in-plane rotational (drilling) stiffness of a shell element is approximate. If the slab mid-surface is above the beam centerline, :ref:`rigidLink` ``beam`` is used instead to connect the two nodes.

* **Tied lateral boundaries in site response analysis.** In a soil column used for one-dimensional site response, the nodes at the same depth on the two lateral boundaries are tied together in the horizontal degree-of-freedom, and often in the vertical one as well. The soil column then deforms in simple shear, as a slice of a laterally infinite soil layer would. When the soil is modeled with coupled displacement-pore pressure (u-p) elements, whose nodes have **ndf** = 3 in 2d with the pore pressure as degree-of-freedom 3, only the displacement degrees-of-freedom (**1 2**) are tied and the pore pressure is left free.

* **Beam-to-column connections in frame models.** To model the rotational behavior of a connection, for example a semi-rigid or yielding beam-to-column connection, two nodes are placed at the joint: one at the end of the column and one at the end of the beam. A :ref:`zeroLength` element with a rotational material connects them, and **equalDOF** ties their translational degrees-of-freedom (**1 2** in 2d; **1 2 3** in 3d, usually together with the two rotations the spring does not model). The joint then moves as one point, while the beam rotates relative to the column only through the spring. If the translations are tied and no spring is added, the connection is a pin.

* **Zero-length plastic hinges.** In concentrated plasticity frame models, the nonlinear behavior of a member is lumped into rotational springs at its ends, e.g. at the base of a column or at the ends of a beam. Each hinge uses the same arrangement as the connection above: two nodes at the same location, a :ref:`zeroLength` element with a rotational material between them, and **equalDOF** on all the other degrees-of-freedom.

* **Leaning columns in 2d frame models.** In a 2d model of one lateral-load-resisting frame, the gravity loads carried by the rest of the building are placed on a separate "leaning" column of truss or elastic elements with pinned ends. **equalDOF** ties the horizontal degree-of-freedom (**1**) of each leaning column node to a frame node on the same floor. The P-Delta effect of those gravity loads then acts on the frame, while the leaning column adds no lateral stiffness.

* **Axially rigid floors in 2d frame models.** To model a floor that is rigid in its own plane, the horizontal degree-of-freedom (**1**) of every node on a floor is tied to that of one node on the same floor. This is the 2d version of the :ref:`rigidDiaphragm` command, and removes the axial deformation of the beams.

.. admonition:: Example:

   The following example makes the displacements at degrees-of-freedom **1**, **3** and **5** at node **33** the same as those at node **2**.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            equalDOF 2 33 1 3 5

      .. tab:: Python

         .. code-block:: python

            ops.equalDOF(2, 33, 1, 3, 5)

.. admonition:: Reference:

   Cook, R.D., Malkus, D.S., Plesha, M. E., and Witt, R. J., "Concepts and Applications of Finite Element Analysis," 4th edition, John Wiley and Sons publishers, 2002.

Code Developed by: |fmk|
