.. _Spload:

sp Command
**********

This command is used to construct a single-point constraint (SP_Constraint) that imposes a value, usually a displacement, on one degree-of-freedom at a node, and add it to the enclosing load pattern. Unlike a constraint created with :ref:`fix`, which holds the degree-of-freedom at zero, the imposed value is scaled by the pattern's time series, so it can vary with time.

.. tabs::

   .. tab:: Tcl

      .. function:: sp $nodeTag $dof $dofValue <-const> <-subtractInit> <-pattern $patternTag>

   .. tab:: Python

      .. code-block:: python

         ops.sp(nodeTag, dof, dofValue, '-const', '-subtractInit', '-pattern', patternTag)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $nodeTag, |integer|, tag of the node to which the constraint is applied
   $dof, |integer|, degree-of-freedom at the node to which the constraint is applied (1 through **ndf**)
   $dofValue, |float|, reference value of the constraint
   -const, |string|, the value is not scaled by the load factor of the pattern (optional)
   -subtractInit, |string|, the value is measured from the displacement the node has when the constraint is added (optional; see note 2)
   $patternTag, |integer|, add the constraint to the pattern with this tag instead of the enclosing one (optional)

.. note::

   #. **$dofValue** is a **reference** value. The value actually imposed at time :math:`t` is the reference value times the load factor :math:`\lambda(t)` from the pattern's :ref:`timeSeries`.
   #. By default the imposed value is the total displacement of the degree-of-freedom. With **-subtractInit** it is instead added to the displacement the node has when the constraint is added, which is useful when the constraint is added after an earlier analysis, e.g. a gravity analysis, has already displaced the node. In the current Python interpreter this option has no effect.
   #. How the constraint is enforced is determined by the :ref:`constraints` command.

.. warning::

   Do not apply an **sp** to a degree-of-freedom that is already constrained, by :ref:`fix` or by another **sp** command. OpenSees does not check for this, and the two constraints will conflict.

.. admonition:: Example:

   The following example imposes a cyclic horizontal displacement on node **3**, using a **Triangle** time series with a period of **10.0** and a reference displacement of **0.5**. The displacement goes from 0.0 up to 0.5, down to -0.5 and back to 0.0 every 10.0 units of time, for 2 cycles.

   1. **Tcl Code**

   .. code-block:: tcl

      timeSeries Triangle 1 0.0 20.0 10.0
      pattern Plain 1 1 {
          sp 3 1 0.5
      }

   2. **Python Code**

   .. code-block:: python

      ops.timeSeries('Triangle', 1, 0.0, 20.0, 10.0)
      ops.pattern('Plain', 1, 1)
      ops.sp(3, 1, 0.5)

Code Developed by: |fmk|
