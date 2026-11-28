.. _LinearAlgorithm:

Linear Algorithm
****************

.. tabs::

   .. tab:: Tcl

      .. function:: algorithm Linear <-initial> <-secant> <-factorOnce>

   .. tab:: Python

      .. code-block:: python

         ops.algorithm('Linear', '-initial', '-secant', '-factorOnce')

.. csv-table:: 
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   -initial, |string|, use the initial stiffness instead of the current tangent (optional)
   -secant, |string|, use the current secant stiffness instead of the current tangent (optional)
   -factorOnce, |string|, "form and factor the matrix only once, and use it for all later steps (optional)"


.. rubric:: Discussion

This command is used to construct a Linear algorithm, which takes a single iteration per step: the system of equations is formed and solved once, and the solution is accepted.

.. note::

   #. For a linear elastic model the matrix does not change during the analysis, so **-factorOnce** saves a great deal of time. Do not use it for a nonlinear model if the matrix should be the tangent at the current step.
   #. No convergence test is used, so convergence is not checked. For a nonlinear model the solution will not be in equilibrium.
   #. Some explicit transient integrators require the Linear algorithm.

.. admonition:: Example:

   The following example creates a Linear algorithm.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            algorithm Linear

      .. tab:: Python

         .. code-block:: python

            ops.algorithm('Linear')

Code Developed by: |fmk|
