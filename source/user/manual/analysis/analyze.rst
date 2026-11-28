.. _analyze:

analyze Command
***************

This command is used to perform a number of steps of the analysis defined by the :ref:`analysis` command. It returns a value that says whether the steps were successful.

.. tabs::

   .. tab:: Tcl

      .. function:: analyze $numIncr <$dt> <$dtMin $dtMax $Jd>

   .. tab:: Python

      .. code-block:: python

         ok = ops.analyze(numIncr, dt, dtMin, dtMax, Jd)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $numIncr, |integer|, number of analysis steps to perform
   $dt, |float|, "time step. Required for a **Transient** or **VariableTransient** analysis; not used for a **Static** analysis"
   $dtMin $dtMax, |float|, "minimum and maximum time steps. Required for a **VariableTransient** analysis only"
   $Jd, |integer|, "target number of iterations per step. Required for a **VariableTransient** analysis only: the time step is reduced if a step takes more iterations than this, and increased if it takes fewer"

The command returns:

* **0** if all the steps were successful.
* a **negative** value if a step failed, e.g. because the solution algorithm did not converge. The analysis stops at the step that failed, and the model is returned to its state at the end of the last converged step.

.. note::

   #. If a step fails, the model, i.e. the displacements, the state of the elements and materials, and the time, is returned to its state at the last converged step. The failed step can therefore be tried again, e.g. with a different solution algorithm, as in the examples of the :ref:`getTime` and :ref:`nodeDisp` commands.

.. admonition:: Example 1: Static analysis

   The following example defines a static analysis and performs **10** steps, each applying **0.1** of the load.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            system SuperLU
            constraints Transformation
            numberer RCM
            test NormDispIncr 1.0e-12 10 3
            algorithm Newton
            integrator LoadControl 0.1
            analysis Static
            set ok [analyze 10]

      .. tab:: Python

         .. code-block:: python

            ops.system('SuperLU')
            ops.constraints('Transformation')
            ops.numberer('RCM')
            ops.test('NormDispIncr', 1.0e-12, 10, 3)
            ops.algorithm('Newton')
            ops.integrator('LoadControl', 0.1)
            ops.analysis('Static')
            ok = ops.analyze(10)

.. admonition:: Example 2: Transient analysis

   The following example defines a transient analysis and performs **2000** steps with a time step of **0.02**. If a step fails, it is tried again divided into **10** substeps; if a substep fails, it is divided again, down to **3** levels of subdivision (the ``-numSubLevels`` and ``-numSubSteps`` options of the :ref:`analysis` command).

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            system SuperLU
            constraints Transformation
            numberer RCM
            test NormDispIncr 1.0e-12 10 3
            algorithm Newton
            integrator Newmark 0.5 0.25
            analysis Transient -numSubLevels 3 -numSubSteps 10
            set ok [analyze 2000 0.02]

      .. tab:: Python

         .. code-block:: python

            ops.system('SuperLU')
            ops.constraints('Transformation')
            ops.numberer('RCM')
            ops.test('NormDispIncr', 1.0e-12, 10, 3)
            ops.algorithm('Newton')
            ops.integrator('Newmark', 0.5, 0.25)
            ops.analysis('Transient', '-numSubLevels', 3, '-numSubSteps', 10)
            ok = ops.analyze(2000, 0.02)

Code Developed by: |fmk|
