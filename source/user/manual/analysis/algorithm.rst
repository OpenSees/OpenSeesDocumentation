.. _algorithm:

algorithm Command
*****************

.. tabs::

   .. tab:: Tcl

      .. function:: algorithm $algorithmType $arg1 ...

   .. tab:: Python

      .. code-block:: python

         ops.algorithm(algorithmType, *args)

.. csv-table:: 
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $algorithmType, |string|, the type of solution algorithm
   $arg1 ..., |list|, arguments that depend on the type

The following subsections contain information about each type of solution algorithm and its arguments:

.. toctree::
   :maxdepth: 1

   algorithm/LinearAlgorithm
   algorithm/Newton
   algorithm/NewtonLineSearch
   algorithm/ModifiedNewton
   algorithm/KrylovNewton
   algorithm/SecantNewton
   algorithm/PeriodicNewton
   algorithm/RaphsonNewton
   algorithm/BFGS
   algorithm/Broyden
   algorithm/ExpressNewton


.. rubric:: Discussion

This command is used to construct the SolutionAlgorithm object, which determines the sequence of steps taken to solve the nonlinear equilibrium equations at each step of the analysis.

The algorithms differ mainly in how often the tangent is formed and factored, which is the most expensive part of each iteration:

.. csv-table::
   :header: "Algorithm", "Tangent", "Notes"
   :widths: 20, 30, 50

   :ref:`LinearAlgorithm`, once per step, "one iteration per step; convergence is not checked"
   :ref:`Newton`, every iteration, "fast (quadratic) convergence near the solution; the default"
   :ref:`NewtonLineSearch`, every iteration, "Newton with a line search to scale each correction; helps when convergence is slow"
   :ref:`ModifiedNewton`, once per step, "cheaper iterations, but more of them"
   :ref:`KrylovNewton`, once per step, "modified Newton with Krylov subspace acceleration"
   :ref:`SecantNewton`, once per step, "modified Newton with a secant acceleration"
   :ref:`PeriodicNewton`, "every **maxDim** iterations", "modified Newton that forms a new tangent periodically; no acceleration"
   :ref:`RaphsonNewton`, every iteration, "Newton with separate choice of the tangent at the start of the step and in later iterations"
   :ref:`BFGS`, "every **count** iterations", "rank-two updates of the tangent; symmetric systems"
   :ref:`Broyden`, "every **count** iterations", "rank-one updates of the tangent; general systems"
   :ref:`ExpressNewton`, constant, "a fixed number of iterations per step; convergence is not checked; transient analysis only"

.. note::

   #. If no algorithm has been created when the :ref:`analysis` command is given, a **Newton** algorithm is used.
   #. The algorithm can be changed during the analysis, e.g. to try a different algorithm for a step that fails to converge (see the examples of the :ref:`getTime` and :ref:`nodeDisp` commands).
   #. Create the convergence :ref:`test` before the algorithm. In versions up to 3.8.0, the **BFGS**, **Broyden**, **KrylovNewton** and **NewtonLineSearch** algorithms give an error if no test has been created.

Code Developed by: |fmk|
