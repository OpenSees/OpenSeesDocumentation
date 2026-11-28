.. _ModifiedNewton:

Modified Newton Algorithm
*************************

.. tabs::

   .. tab:: Tcl

      .. function:: algorithm ModifiedNewton <-initial> <-secant> <-hall <$iFactor $cFactor>> <-factorOnce>

   .. tab:: Python

      .. code-block:: python

         ops.algorithm('ModifiedNewton', '-initial', '-secant', '-hall', iFactor, cFactor, '-factorOnce')

.. csv-table:: 
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   -initial, |string|, "use the initial stiffness (optional)"
   -secant, |string|, "use the current secant stiffness instead of the current tangent (optional)"
   $iFactor $cFactor, |float|, "with **-hall**, use the combination :math:`iFactor \, \mathbf{K}_{init} + cFactor \, \mathbf{K}_{current}` of the initial and current stiffness (optional: default = 0.1 and 0.9)"
   -factorOnce, |string|, "assemble and factor the matrix in the first step, and keep it for all later steps, until the domain changes, e.g. nodes or elements are added or removed (optional)"


.. rubric:: Discussion

This command is used to construct a ModifiedNewton algorithm, which uses the modified Newton-Raphson method to solve the nonlinear equilibrium equations. It is the :ref:`Newton` method, except that the matrix is formed and factored only in the first iteration of each step, and is used for all the iterations of the step. Each iteration is therefore much cheaper than a Newton iteration, but more iterations are needed to converge.

.. note::

   Modified Newton already uses one matrix for all the iterations of each step. ``-factorOnce`` keeps that same matrix for the later steps, instead of forming it again at each step. The matrix is the current tangent by default, or the initial stiffness with ``-initial``. ``-initial`` turns on ``-factorOnce`` automatically.

.. admonition:: Example:

   The following example creates a ModifiedNewton algorithm that uses the initial stiffness.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            algorithm ModifiedNewton -initial

      .. tab:: Python

         .. code-block:: python

            ops.algorithm('ModifiedNewton', '-initial')

Code Developed by: |fmk|
