.. _constraintsLagrange:

Lagrange Multiplier Constraint Handler
**************************************

.. tabs::

   .. tab:: Tcl

      .. function:: constraints Lagrange <$alphaS $alphaM>

   .. tab:: Python

      .. code-block:: python

         ops.constraints('Lagrange', alphaS, alphaM)

.. csv-table:: 
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $alphaS, |float|, ":math:`\alpha_S` factor for the single-point constraints (optional: default = 1.0)"
   $alphaM, |float|, ":math:`\alpha_M` factor for the multi-point (and equation) constraints (optional: default = 1.0)"


.. rubric:: Discussion

This command is used to construct a Lagrange multiplier constraint handler, which enforces the constraints by adding a Lagrange multiplier, a new unknown, for each constraint to the system of equations. The constraints are enforced exactly.

The constraints of the model can all be written as a set of linear equations [1]_,

.. math::

   \mathbf{C} \, \mathbf{U} = \mathbf{Q}

where :math:`\mathbf{U}` are the displacements, each row of :math:`\mathbf{C}` is one constraint, and :math:`\mathbf{Q}` is zero for homogeneous constraints. For example, a :ref:`fix` is a row with a single 1, and an :ref:`equalDOF` is a row with +1 and -1. The constraints are to be enforced on the equilibrium equations :math:`\mathbf{K} \, \mathbf{U} = \mathbf{P}`.

In the Lagrange multiplier method, a new unknown, the Lagrange multiplier :math:`\boldsymbol{\lambda}`, is added for each constraint, and the stationary point of :math:`\Pi(\mathbf{U}) + \boldsymbol{\lambda}^T (\mathbf{C} \, \mathbf{U} - \mathbf{Q})` is found, where :math:`\Pi` is the potential energy. This gives the larger system

.. math::

   \begin{bmatrix} \mathbf{K} & \alpha \, \mathbf{C}^T \\ \alpha \, \mathbf{C} & \mathbf{0} \end{bmatrix}
   \begin{bmatrix} \mathbf{U} \\ \boldsymbol{\lambda} \end{bmatrix} =
   \begin{bmatrix} \mathbf{P} \\ \alpha \, \mathbf{Q} \end{bmatrix}

where :math:`\alpha` is :math:`\alpha_S` for the single-point constraints and :math:`\alpha_M` for the multi-point constraints. The factors scale the constraint equations, which can improve the conditioning of the system when the terms of :math:`\mathbf{K}` and :math:`\mathbf{C}` are of very different size; they change :math:`\boldsymbol{\lambda}` but not :math:`\mathbf{U}`. The constraints are satisfied exactly, and the multipliers are the forces needed to enforce them, e.g. the reactions. The zero block on the diagonal makes the system indefinite (see the warning below).

.. note::

   All kinds of constraint are supported: homogeneous and non-homogeneous single-point constraints, multi-point constraints with any constraint matrix, and equation constraints (:ref:`equationConstraint`).

.. warning::

   The rows and columns of the Lagrange multipliers have zeros on the diagonal, so the system of equations is not positive definite. A system for symmetric positive definite matrices, e.g. **BandSPD** or **ProfileSPD**, cannot be used. Use a general system that pivots, e.g. **Umfpack**, **SuperLU** or **BandGeneral** (see the :ref:`system` command).

.. admonition:: Example:

   The following example creates a Lagrange multiplier constraint handler.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            constraints Lagrange

      .. tab:: Python

         .. code-block:: python

            ops.constraints('Lagrange')

Code Developed by: |fmk|

.. [1] Cook, R.D., Malkus, D.S., Plesha, M. E., and Witt, R. J., "Concepts and Applications of Finite Element Analysis," 4th edition, John Wiley and Sons publishers, 2002.
