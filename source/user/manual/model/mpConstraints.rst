MP_Constraint Commands
**********************

Commands to create multi-point constraints, i.e. constraints that relate the response of degrees-of-freedom at one node to the response of degrees-of-freedom at another node.

.. toctree::
   :maxdepth: 1

   mp_constraint/equalDOF
   mp_constraint/rigidDiaphragm
   mp_constraint/rigidLink
   mp_constraint/equationConstraint

.. rubric:: Background

A multi-point constraint (MP_Constraint) defines the response of one or more degrees-of-freedom at one node, the **constrained** node, in terms of the response of degrees-of-freedom at another node, the **retained** node:

.. math::

   U_c = C_{cr} \, U_r

where:

* :math:`U_c` is the vector of displacements at the constrained degrees-of-freedom of the constrained node,
* :math:`U_r` is the vector of displacements at the retained degrees-of-freedom of the retained node, and
* :math:`C_{cr}` is the constraint (transformation) matrix relating the two.

The retained node's degrees-of-freedom stay in the system of equations. The constrained node's degrees-of-freedom are either removed from it, or kept and the constraint enforced with additional terms, depending on the handler chosen with the :ref:`constraints` command.

The commands differ in the matrix :math:`C_{cr}` they create:

* :ref:`equalDOF` makes the listed degrees-of-freedom move together, so :math:`C_{cr}` is the identity matrix.
* :ref:`rigidLink` connects two nodes as if by a rigid **bar** (:math:`C_{cr}` is the identity matrix for the translations) or a rigid **beam** (:math:`C_{cr}` also includes terms that depend on the distance between the nodes, based on small rotations).
* :ref:`rigidDiaphragm` creates one constraint for each constrained node, making it move as if joined to the retained node by a plane that is rigid in its own plane, such as a stiff floor slab.

In structural analysis, these are used for example to join nodes that belong to different parts of a model, to model rigid offsets at beam-column joints, and to model rigid floors.

An :ref:`equationConstraint` is more general. It relates one degree-of-freedom at a constrained node to a linear combination of degrees-of-freedom at any number of retained nodes.
