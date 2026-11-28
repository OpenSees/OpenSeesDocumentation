.. _constraints:

constraints Command
*******************

.. tabs::

   .. tab:: Tcl

      .. function:: constraints $constraintType $arg1 ...

   .. tab:: Python

      .. code-block:: python

         ops.constraints(constraintType, *args)

.. csv-table:: 
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $constraintType, |string|, "the type of constraint handler: **Plain**, **Transformation**, **Penalty**, **Lagrange** or **Auto**"
   $arg1 ..., |list|, arguments that depend on the type

The following subsections contain information about each type of constraint handler and its arguments:

.. toctree::
   :maxdepth: 1

   constraint/PlainConstraints
   constraint/TransformationMethod
   constraint/PenaltyMethod
   constraint/lagrangeMultipliers
   constraint/Auto


.. rubric:: Discussion

This command is used to construct the ConstraintHandler object, which determines how the constraints of the model are enforced in the system of equations. Constraints define the value of a degree-of-freedom (single-point constraints, e.g. from :ref:`fix` and :ref:`sp <Spload>`), or a relationship between degrees-of-freedom (multi-point constraints, e.g. from :ref:`equalDOF`, :ref:`rigidLink` and :ref:`rigidDiaphragm`, and :ref:`equationConstraint`).

The handlers differ in the constraints they can enforce and in how they do it:

.. csv-table::
   :header: "Handler", "Method", "Constraints supported", "Notes"
   :widths: 15, 25, 30, 30

   :ref:`constraintsPlain`, "constrained dofs removed", "homogeneous SP; MP with identity matrix (e.g. equalDOF)", "others are ignored or treated as zero, with a warning"
   :ref:`constraintsTransformation`, "constrained dofs removed (static condensation)", "SP (incl. non-zero); MP", "exact; no equation constraints"
   :ref:`constraintsPenalty`, "stiff springs added", "all", "approximate; penalty values must be chosen"
   :ref:`constraintsLagrange`, "Lagrange multipliers added", "all", "exact; system not positive definite"
   :ref:`constraintsAuto`, "transformation for SP, penalty for MP", "SP (incl. non-zero); MP", "penalty values chosen automatically"

.. rubric:: Theory

The constraints can all be written as linear equations, :math:`\mathbf{C} \, \mathbf{U} = \mathbf{Q}`, to be enforced on the equilibrium equations :math:`\mathbf{K} \, \mathbf{U} = \mathbf{P}`. The three general methods do this in different ways (see the page of each handler for the equations):

.. csv-table::
   :header: "Method", "Constraints satisfied", "Size of system", "Symmetry and positive definiteness of K kept", "Limitations"
   :widths: 15, 15, 12, 18, 40

   :ref:`Transformation <constraintsTransformation>`, exactly, smaller, yes, "no chains of constraints or doubly constrained dofs; no equation constraints"
   :ref:`Penalty <constraintsPenalty>`, "approximately (error ~ 1/:math:`\alpha`)", same, yes, "penalty values must be chosen: too small gives large errors, too large gives ill-conditioning"
   :ref:`Lagrange <constraintsLagrange>`, exactly, larger, "no (indefinite)", "needs a pivoting solver; the multipliers give the constraint forces"

.. note::

   If no constraint handler has been created when the :ref:`analysis` command is given, a **Plain** handler is used.

Code Developed by: |fmk|
