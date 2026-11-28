.. _NormDispAndUnbalance:

NormDispAndUnbalance and NormDispOrUnbalance Tests
**************************************************

.. tabs::

   .. tab:: Tcl

      .. function:: test NormDispAndUnbalance $tolIncr $tolR $iter <$pFlag> <$nType> <$maxIncr>

   .. tab:: Python

      .. code-block:: python

         ops.test('NormDispAndUnbalance', tolIncr, tolR, iter, pFlag, nType, maxIncr)

.. csv-table:: 
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $tolIncr, |float|, tolerance on the norm of the displacement increment :math:`\mathbf{x}`
   $tolR, |float|, tolerance on the norm of the unbalance :math:`\mathbf{b}`
   $iter, |integer|, maximum number of iterations before the step fails
   $pFlag, |integer|, "| print flag (optional: default = 0):
   | **0** print nothing
   | **1** print the norms at each iteration
   | **2** print the norms and number of iterations at the end of a successful step
   | **4** print the norms, and the :math:`\Delta \mathbf{U}` and :math:`\mathbf{R}(\mathbf{U})` vectors, at each iteration
   | **5** if the step fails to converge in **$iter** iterations, print a warning BUT RETURN SUCCESS
   | **6** as 2 and 5 together"
   $nType, |integer|, "type of norm: **0** max-norm, **1** 1-norm, **2** 2-norm, ... (optional: default = 2)"
   $maxIncr, |integer|, "maximum number of times the norms may increase before the step fails (optional: default = $iter)"


.. rubric:: Discussion

These commands are used to construct convergence tests that use both the norm of the displacement increment, :math:`\mathbf{x}`, and the norm of the unbalance, :math:`\mathbf{b}`, of the matrix equation :math:`\mathbf{A} \mathbf{x} = \mathbf{b}`. The two tests differ in when the step has converged:

* **NormDispAndUnbalance**: when **both** :math:`\left\| \mathbf{x} \right\| \le tolIncr` **and** :math:`\left\| \mathbf{b} \right\| \le tolR`.
* **NormDispOrUnbalance**: when **either** :math:`\left\| \mathbf{x} \right\| \le tolIncr` **or** :math:`\left\| \mathbf{b} \right\| \le tolR`.

.. note::

   #. **NormDispOrUnbalance** takes the same arguments as **NormDispAndUnbalance**.

.. admonition:: Example:

   The following example creates a NormDispAndUnbalance test with tolerances of **1.0e-8** on the displacement increment and **1.0e-6** on the unbalance, and a maximum of **10** iterations.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            test NormDispAndUnbalance 1.0e-8 1.0e-6 10

      .. tab:: Python

         .. code-block:: python

            ops.test('NormDispAndUnbalance', 1.0e-8, 1.0e-6, 10)

Code Developed by: |fmk|
