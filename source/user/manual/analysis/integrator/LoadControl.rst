.. _LoadControl:

LoadControl Integrator
**********************

.. tabs::

   .. tab:: Tcl

      .. function:: integrator LoadControl $dLambda <$numIter $minLambda $maxLambda>

   .. tab:: Python

      .. code-block:: python

         ops.integrator('LoadControl', dLambda, numIter, minLambda, maxLambda)

.. csv-table:: 
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $dLambda, |float|, "the increment :math:`\Delta \lambda` in the load factor (pseudo time) at each step"
   $numIter, |integer|, "the number of iterations the user would like the algorithm to take to converge; the step size is adjusted by the ratio of this number to the number taken in the previous step (optional: default = 1)"
   $minLambda, |float|, "the minimum load factor increment (optional: default = $dLambda)"
   $maxLambda, |float|, "the maximum load factor increment (optional: default = $dLambda)"


.. rubric:: Discussion

This command is used to construct a LoadControl integrator, for a static analysis. At each step the time in the domain is incremented by :math:`\Delta \lambda`. The loads applied then depend on the active load patterns (those not set constant) and the time series of those patterns. If the only active loads are in load patterns with a **Linear** time series with a factor of 1.0, the time is the load factor, and this integrator is the classical load control method, in which the load factor is incremented by :math:`\Delta \lambda` at each step.

The optional arguments are used to change the step size during the analysis: to increase it when convergence is fast, and to decrease it when convergence is slow. The increment at step :math:`n` is

.. math::

   \Delta \lambda_n = \max \left( \Delta \lambda_{min}, \min \left( \Delta \lambda_{max}, \frac{numIter}{lastNumIter} \Delta \lambda_{n-1} \right) \right)

where *lastNumIter* is the number of iterations taken to converge in the previous step.

.. note::

   #. The three optional arguments must be given together.
   #. Load control cannot trace a response past a limit point, i.e. where the stiffness becomes zero or negative, as the load must then decrease. Use :ref:`DisplacementControl` or :ref:`ArcLengthControl` instead.

.. admonition:: Example:

   The following example creates a LoadControl integrator with a step size of **0.1**. If the full load is applied when the time in the domain is **1.0**, e.g. for a load pattern with a Linear time series, **10** steps are needed to apply it. The second creates one that starts with a step of **0.1**, and adjusts it, between **0.01** and **0.2**, to try to converge in **4** iterations.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            integrator LoadControl 0.1
            analyze 10

            # adaptive step size
            integrator LoadControl 0.1 4 0.01 0.2

      .. tab:: Python

         .. code-block:: python

            ops.integrator('LoadControl', 0.1)
            ops.analyze(10)

            # adaptive step size
            ops.integrator('LoadControl', 0.1, 4, 0.01, 0.2)

Code Developed by: |fmk|
