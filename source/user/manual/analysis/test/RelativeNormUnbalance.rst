.. _RelativeNormUnbalance:

RelativeNormUnbalance Test
**************************

.. tabs::

   .. tab:: Tcl

      .. function:: test RelativeNormUnbalance $tol $iter <$pFlag> <$nType>

   .. tab:: Python

      .. code-block:: python

         ops.test('RelativeNormUnbalance', tol, iter, pFlag, nType)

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


.. rubric:: Discussion

This command is used to construct a convergence test that uses the ratio of the current norm of the right-hand side of the matrix equation, :math:`\mathbf{b}`, to its norm at the first iteration: the step has converged when :math:`\left\| \mathbf{b}_i \right\| / \left\| \mathbf{b}_1 \right\| \le tol`. What the right-hand side :math:`\mathbf{b}` and the solution :math:`\mathbf{x}` are depends on the integrator and constraint handler. Usually, though not always, :math:`\mathbf{b}` is the unbalanced force and :math:`\mathbf{x}` the displacement increment.

.. note::

   #. As the norm is compared with that of the first iteration, at least two iterations are always needed to converge.
   #. If the unbalance is already very small at the first iteration, the test may never be satisfied, even though the solution has converged, as machine precision limits how small the unbalance can become.

.. admonition:: Example:

   The following example creates a RelativeNormUnbalance test with a tolerance of **1.0e-6** and a maximum of **10** iterations.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            test RelativeNormUnbalance 1.0e-6 10

      .. tab:: Python

         .. code-block:: python

            ops.test('RelativeNormUnbalance', 1.0e-6, 10)

Code Developed by: |fmk|
