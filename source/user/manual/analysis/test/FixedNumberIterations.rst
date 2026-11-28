.. _FixedNumberIterations:

FixedNumIter Test
*****************

.. tabs::

   .. tab:: Tcl

      .. function:: test FixedNumIter $iter <$pFlag> <$nType>

   .. tab:: Python

      .. code-block:: python

         ops.test('FixedNumIter', iter, pFlag, nType)

.. csv-table:: 
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $iter, |integer|, number of iterations performed in every step
   $pFlag, |integer|, "| print flag (optional: default = 0):
   | **0** print nothing
   | **1** print the norms at each iteration
   | **2** print the norms and number of iterations at the end of a successful step
   | **4** print the norms, and the :math:`\Delta \mathbf{U}` and :math:`\mathbf{R}(\mathbf{U})` vectors, at each iteration
   | **5** if the step fails to converge in **$iter** iterations, print a warning BUT RETURN SUCCESS
   | **6** as 2 and 5 together"
   $nType, |integer|, "type of norm: **0** max-norm, **1** 1-norm, **2** 2-norm, ... (optional: default = 2)"


.. rubric:: Discussion

This command is used to construct a convergence test that performs a fixed number of iterations in every step, and then accepts the solution, without checking whether it has converged. The norms are only computed for printing.

.. warning::

   As convergence is not checked, the solution may not be in equilibrium. Use it only where this is acceptable, e.g. with algorithms or integrators designed for a fixed number of iterations.

.. admonition:: Example:

   The following example creates a FixedNumIter test that performs **3** iterations in every step.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            test FixedNumIter 3

      .. tab:: Python

         .. code-block:: python

            ops.test('FixedNumIter', 3)

Code Developed by: |fmk|
