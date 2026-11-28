.. _constraintsTransformation:

Transformation Constraint Handler
*********************************

.. tabs::

   .. tab:: Tcl

      .. function:: constraints Transformation

   .. tab:: Python

      .. code-block:: python

         ops.constraints('Transformation')


.. rubric:: Discussion

This command is used to construct a Transformation constraint handler, which enforces the constraints by the transformation method, also known as static condensation. The constrained degrees-of-freedom are expressed in terms of the retained degrees-of-freedom and removed from the system of equations, so the constraints are enforced exactly and no new unknowns or penalty numbers are added.

The constraints of the model can all be written as a set of linear equations [1]_,

.. math::

   \mathbf{C} \, \mathbf{U} = \mathbf{Q}

where :math:`\mathbf{U}` are the displacements, each row of :math:`\mathbf{C}` is one constraint, and :math:`\mathbf{Q}` is zero for homogeneous constraints. For example, a :ref:`fix` is a row with a single 1, and an :ref:`equalDOF` is a row with +1 and -1. The constraints are to be enforced on the equilibrium equations :math:`\mathbf{K} \, \mathbf{U} = \mathbf{P}`.

In the transformation method the displacements are split into the retained degrees-of-freedom, :math:`\mathbf{U}_r`, and the constrained degrees-of-freedom, which are written in terms of the retained ones, e.g. :math:`\mathbf{U}_c = \mathbf{C}_{cr} \mathbf{U}_r` for a multi-point constraint. This gives

.. math::

   \mathbf{U} = \mathbf{T} \, \mathbf{U}_r + \mathbf{U}_0

where :math:`\mathbf{T}` contains the :math:`\mathbf{C}_{cr}` terms and :math:`\mathbf{U}_0` the prescribed values. Substituting into the equilibrium equations and premultiplying by :math:`\mathbf{T}^T` gives the smaller system

.. math::

   \left( \mathbf{T}^T \mathbf{K} \, \mathbf{T} \right) \mathbf{U}_r = \mathbf{T}^T \left( \mathbf{P} - \mathbf{K} \, \mathbf{U}_0 \right)

The constraints are satisfied exactly, the system is smaller, and it keeps the symmetry and positive definiteness of :math:`\mathbf{K}`. As :math:`\mathbf{T}` is formed node by node from each constraint, a degree-of-freedom constrained twice, or a retained degree-of-freedom that is itself constrained, cannot be represented (see the warning below).

.. note::

   #. Single-point constraints are not enforced through the system of equations: the displacements at the constrained degrees-of-freedom are set directly at the start of each step. This includes non-zero values, e.g. from the :ref:`sp <Spload>` and :ref:`imposedMotion` commands.
   #. Multi-point constraints with any constraint matrix can be enforced, e.g. from the :ref:`equalDOF`, :ref:`rigidLink` and :ref:`rigidDiaphragm` commands.
   #. Equation constraints (:ref:`equationConstraint`) are not supported. Use the :ref:`constraintsPenalty` or :ref:`constraintsLagrange` handler.

.. warning::

   The transformation method does not follow chains of constraints, so care must be taken when several constraints are applied:

   #. If a node is fixed, constrain it with the :ref:`fix` command, and not with :ref:`equalDOF` or another kind of constraint.
   #. When several nodes are constrained, make sure that a retained node is not itself constrained by another constraint.

.. admonition:: Example:

   The following example creates a Transformation constraint handler.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            constraints Transformation

      .. tab:: Python

         .. code-block:: python

            ops.constraints('Transformation')

Code Developed by: |fmk|

.. [1] Cook, R.D., Malkus, D.S., Plesha, M. E., and Witt, R. J., "Concepts and Applications of Finite Element Analysis," 4th edition, John Wiley and Sons publishers, 2002.
