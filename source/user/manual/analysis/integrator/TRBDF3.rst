.. _TRBDF3:

TRBDF3 Integrator
*****************

.. tabs::

   .. tab:: Tcl

      .. function:: integrator TRBDF3

   .. tab:: Python

      .. code-block:: python

         ops.integrator('TRBDF3')


.. rubric:: Discussion

This command is used to construct a TRBDF3 integrator, for a transient analysis. It extends the :ref:`TRBDF2` composite scheme of Bathe and Baig [BatheBaig2005]_ to three sub-steps: the first uses the Trapezoidal rule, the second the three point Backward Euler method, and the third the Houbolt method. Like TRBDF2, it is used in an attempt to conserve energy and momentum, which Newmark does not always do, while damping out the high frequency modes.

.. note::

   #. The implementation does not divide a step into sub-steps: it cycles between the Trapezoidal, Backward Euler and Houbolt methods from one step to the next. To compare with the papers, or with Newmark or another integrator, use a time step of :math:`\Delta t/3`.
   #. If the time step changes, the cycle restarts with the Trapezoidal rule.
   #. **Bathe3** is another name for this integrator.

.. admonition:: Example:

   The following example creates a TRBDF3 integrator, and uses a time step of one third of 0.01.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            integrator TRBDF3
            analysis Transient
            analyze 300 [expr 0.01/3.0]

      .. tab:: Python

         .. code-block:: python

            ops.integrator('TRBDF3')
            ops.analysis('Transient')
            ops.analyze(300, 0.01/3.0)

.. [BatheBaig2005] Bathe, K.J. and Baig, M.M.I. "On a composite implicit time integration procedure for nonlinear dynamics", Computers and Structures, 83, 2513-2524, 2005.

Code Developed by: Kevin Mackie, University of Central Florida
