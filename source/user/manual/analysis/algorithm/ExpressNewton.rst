.. _ExpressNewton:

ExpressNewton Algorithm
***********************

.. tabs::

   .. tab:: Tcl

      .. function:: algorithm ExpressNewton <$iter <$kMultiplier>> <-initialTangent> <-currentTangent> <-factorOnce>

   .. tab:: Python

      .. code-block:: python

         ops.algorithm('ExpressNewton', iter, kMultiplier, '-initialTangent', '-currentTangent', '-factorOnce')

.. csv-table:: 
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $iter, |integer|, "constant number of iterations per step (optional: default = 2)"
   $kMultiplier, |float|, "multiplier on the stiffness in the system matrix, to give unconditional stability for hardening systems, as discussed in [1]_ (optional: default = 1.0)"
   -initialTangent, |string|, "use the initial stiffness in the system matrix (optional). Also accepted as ``-initial``; turns on ``-factorOnce`` automatically"
   -currentTangent, |string|, "use the current stiffness in the system matrix (optional; the default)"
   -factorOnce, |string|, "factor the system matrix only once, and use it for later steps until the domain changes (optional). Recommended for efficiency [1]_. Without it the matrix is factored at every step"


.. rubric:: Discussion

This command is used to construct an ExpressNewton algorithm for nonlinear structural dynamics. It accepts the solution after a constant number of Newton-Raphson iterations, using a constant system matrix. It should only be used with transient integrators.

The strategy of the ExpressNewton algorithm is to use a typical transient integrator and accept the solution after a constant number of iterations with a constant system matrix. The algorithm keeps the advantages of the transient integrator, such as unconditional stability, order of accuracy, and the numerical dissipation that suppresses spurious high-frequency oscillation. Using a constant matrix minimizes the cost of the matrix operations, which can make a response history analysis much faster with any transient integrator.

.. note::

   **$iter** and **$kMultiplier** are read in that order before the options. To give an option, both must be given first, e.g. ``algorithm ExpressNewton 2 1.0 -initialTangent``.

.. warning::

   Convergence is not checked. The algorithm performs a constant number of iterations and then goes to the next step.

.. admonition:: Example:

   The following example creates an ExpressNewton algorithm that performs **2** iterations per step, using the initial stiffness factored only once.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            algorithm ExpressNewton 2 1.0 -initialTangent

      .. tab:: Python

         .. code-block:: python

            ops.algorithm('ExpressNewton', 2, 1.0, '-initialTangent')

Code Developed by: Yuli Huang

.. [1] Xu J, Huang Y, Qu Z. 2020. `An efficient and unconditionally stable numerical algorithm for nonlinear structural dynamics <https://www.researchgate.net/publication/342098037_An_efficient_and_unconditionally_stable_numerical_algorithm_for_nonlinear_structural_dynamics>`_. International Journal for Numerical Methods in Engineering, 121(20):4614-29. https://doi.org/10.1002/nme.6456
