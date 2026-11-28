.. _constraintsPlain:

Plain Constraint Handler
************************

.. tabs::

   .. tab:: Tcl

      .. function:: constraints Plain

   .. tab:: Python

      .. code-block:: python

         ops.constraints('Plain')


.. rubric:: Discussion

This command is used to construct a Plain constraint handler. It removes the constrained degrees-of-freedom from the system of equations. It can only enforce:

* homogeneous single-point constraints, i.e. those that hold a degree-of-freedom at zero, e.g. created with the :ref:`fix` command, and
* multi-point constraints whose constraint matrix is the identity, e.g. created with the :ref:`equalDOF` command.

.. warning::

   #. A single-point constraint with a non-zero value, e.g. from the :ref:`sp <Spload>` or :ref:`imposedMotion` commands, is treated as zero, with a warning.
   #. A multi-point constraint whose constraint matrix is not the identity, e.g. from the :ref:`rigidLink` ``beam`` or :ref:`rigidDiaphragm` commands, is ignored, with a warning.
   #. It does not follow chains of constraints, i.e. the constrained node of one multi-point constraint cannot be the retained node of another.

   For these cases use the :ref:`constraintsTransformation`, :ref:`constraintsPenalty`, :ref:`constraintsLagrange` or :ref:`constraintsAuto` handler.

.. admonition:: Example:

   The following example creates a Plain constraint handler.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            constraints Plain

      .. tab:: Python

         .. code-block:: python

            ops.constraints('Plain')

Code Developed by: |fmk|
