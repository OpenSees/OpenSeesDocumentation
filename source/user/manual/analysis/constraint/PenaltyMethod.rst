.. _constraintsPenalty:

Penalty Constraint Handler
**************************

.. tabs::

   .. tab:: Tcl

      .. function:: constraints Penalty $alphaS $alphaM

   .. tab:: Python

      .. code-block:: python

         ops.constraints('Penalty', alphaS, alphaM)

.. csv-table:: 
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $alphaS, |float|, :math:`\alpha_S` penalty factor for the single-point constraints
   $alphaM, |float|, ":math:`\alpha_M` penalty factor for the multi-point (and equation) constraints"


.. rubric:: Discussion

This command is used to construct a Penalty constraint handler, which enforces the constraints by the penalty method: for each constraint a stiff spring, of stiffness equal to the penalty factor, is added to the system of equations. The size of the system is unchanged, and the constraints are enforced approximately.

The constraints of the model can all be written as a set of linear equations [1]_,

.. math::

   \mathbf{C} \, \mathbf{U} = \mathbf{Q}

where :math:`\mathbf{U}` are the displacements, each row of :math:`\mathbf{C}` is one constraint, and :math:`\mathbf{Q}` is zero for homogeneous constraints. For example, a :ref:`fix` is a row with a single 1, and an :ref:`equalDOF` is a row with +1 and -1. The constraints are to be enforced on the equilibrium equations :math:`\mathbf{K} \, \mathbf{U} = \mathbf{P}`.

In the penalty method, a stiff spring is added for each constraint, i.e. the term :math:`\frac{\alpha}{2} \left\| \mathbf{C} \, \mathbf{U} - \mathbf{Q} \right\|^2` is added to the potential energy. Minimising it gives

.. math::

   \left( \mathbf{K} + \alpha \, \mathbf{C}^T \mathbf{C} \right) \mathbf{U} = \mathbf{P} + \alpha \, \mathbf{C}^T \mathbf{Q}

where :math:`\alpha` is :math:`\alpha_S` for the single-point constraints and :math:`\alpha_M` for the multi-point constraints. The system is the same size and keeps the symmetry and positive definiteness of :math:`\mathbf{K}`, and any constraint can be handled. The constraints are only satisfied approximately: the error decreases as :math:`\alpha` increases (roughly as :math:`1/\alpha`), but a large :math:`\alpha` makes the system ill-conditioned.

.. note::

   #. All kinds of constraint are supported: homogeneous and non-homogeneous single-point constraints, multi-point constraints with any constraint matrix, and equation constraints (:ref:`equationConstraint`).
   #. The penalty factors are usually chosen several orders of magnitude larger than the stiffness terms of the constrained degrees-of-freedom. The :ref:`constraintsAuto` handler chooses the factors for the multi-point constraints automatically.

.. warning::

   How well the constraints are enforced depends on the penalty factors. If they are too small, the constraints are not enforced strongly enough. If they are too large, the system of equations becomes ill-conditioned, which can cause convergence problems.

.. admonition:: Example:

   The following example creates a Penalty constraint handler with penalty factors of **1.0e10**.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            constraints Penalty 1.0e10 1.0e10

      .. tab:: Python

         .. code-block:: python

            ops.constraints('Penalty', 1.0e10, 1.0e10)

Code Developed by: |fmk|

.. [1] Cook, R.D., Malkus, D.S., Plesha, M. E., and Witt, R. J., "Concepts and Applications of Finite Element Analysis," 4th edition, John Wiley and Sons publishers, 2002.
