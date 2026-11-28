.. _NormUnbalance:

NormUnbalance Test
******************

.. tabs::

   .. tab:: Tcl

      .. function:: test NormUnbalance $tol $iter <$pFlag> <$nType> <$maxTol>

   .. tab:: Python

      .. code-block:: python

         ops.test('NormUnbalance', tol, iter, pFlag, nType, maxIncr, maxTol)

.. csv-table:: 
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $tol, |float|, tolerance used to check for convergence
   $iter, |integer|, maximum number of iterations before the step fails
   $pFlag, |integer|, "| print flag (optional: default = 0):
   | **0** print nothing
   | **1** print the norms at each iteration
   | **2** print the norms and number of iterations at the end of a successful step
   | **4** print the norms, and the :math:`\Delta \mathbf{U}` and :math:`\mathbf{R}(\mathbf{U})` vectors, at each iteration
   | **5** if the step fails to converge in **$iter** iterations, print a warning BUT RETURN SUCCESS
   | **6** as 2 and 5 together"
   $nType, |integer|, "type of norm: **0** max-norm, **1** 1-norm, **2** 2-norm, ... (optional: default = 2)"
   $maxTol, |float|, "the test fails at once if the norm exceeds this value, e.g. because the solution is diverging (optional: default = 1.7e307, i.e. no limit)"
   $maxIncr, |integer|, "Python only: maximum number of times the norm may increase before the step fails (optional: default = $iter)"


.. rubric:: Discussion

This command is used to construct a convergence test that uses the norm of the right-hand side of the matrix equation, i.e. the :math:`\mathbf{b}` vector in :math:`\mathbf{A} \mathbf{x} = \mathbf{b}`, to decide whether convergence has been reached: the step has converged when :math:`\left\| \mathbf{b} \right\| \le tol`. What the right-hand side :math:`\mathbf{b}` and the solution :math:`\mathbf{x}` are depends on the integrator and constraint handler. Usually, though not always, :math:`\mathbf{b}` is the unbalanced force and :math:`\mathbf{x}` the displacement increment.

.. note::

   #. When using the :ref:`constraintsPenalty` constraint handler, the large forces needed to enforce the constraints are included in the :math:`\mathbf{b}` vector. If the penalty factors are very large, these can be large even for very small changes in displacement.
   #. In Python, **$maxIncr** comes before **$maxTol**, so **$maxIncr** must be given to give **$maxTol**. In Tcl, **$maxIncr** cannot be given.

.. admonition:: Example:

   The following example creates a NormUnbalance test with a tolerance of **1.0e-2** on the 2-norm of the unbalance, and a maximum of **10** iterations.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            test NormUnbalance 1.0e-2 10

      .. tab:: Python

         .. code-block:: python

            ops.test('NormUnbalance', 1.0e-2, 10)

Code Developed by: |fmk|
