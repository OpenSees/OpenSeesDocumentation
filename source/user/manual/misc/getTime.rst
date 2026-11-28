.. _getTime:

getTime Command
***************

This command returns the current time in the domain.

.. tabs::

   .. tab:: Tcl

      .. describe:: getTime

   .. tab:: Python

      .. code-block:: python

         currentTime = ops.getTime()

.. note::

   In a transient analysis the time is the real time. In a static analysis it is the pseudo-time advanced by the integrator, e.g. by the load increment of the **LoadControl** integrator (see :ref:`timeSeries`).

.. admonition:: Example 1:

   The following example sets the variable **currentTime** to the current time in the domain.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            set currentTime [getTime]

      .. tab:: Python

         .. code-block:: python

            currentTime = ops.getTime()

.. admonition:: Example 2: Transient analysis

   A common use of **getTime** is to control a loop of analysis steps. The following example runs a transient analysis, one step of **dT** at a time, until the time reaches the end of a ground motion record of **nPts** points at a time step of **dT**. If a step fails to converge with the Newton algorithm, it is tried again with the modified Newton algorithm using the initial stiffness and more iterations, before going back to Newton for the next step. (The **1** at the end of the first **test** command prints the norm at each iteration.) At the end a message says whether the analysis was successful.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            set tFinal [expr $nPts * $dT]
            set tCurrent [getTime]
            set ok 0

            while {$ok == 0 && $tCurrent < $tFinal} {

                set ok [analyze 1 $dT]

                # if the analysis fails, try initial tangent iteration
                if {$ok != 0} {
                    puts "regular Newton failed .. trying an initial stiffness for this step"
                    test NormDispIncr 1.0e-8 1000 1
                    algorithm ModifiedNewton -initial
                    set ok [analyze 1 $dT]
                    if {$ok == 0} {puts "that worked .. back to regular Newton"}
                    test NormDispIncr 1.0e-12 10
                    algorithm Newton
                }

                set tCurrent [getTime]
            }

            # print a message to say whether the analysis was successful
            if {$ok == 0} {
                puts "Transient analysis completed SUCCESSFULLY"
            } else {
                puts "Transient analysis FAILED"
            }

      .. tab:: Python

         .. code-block:: python

            tFinal = nPts * dT
            tCurrent = ops.getTime()
            ok = 0

            while ok == 0 and tCurrent < tFinal:

                ok = ops.analyze(1, dT)

                # if the analysis fails, try initial tangent iteration
                if ok != 0:
                    print('regular Newton failed .. trying an initial stiffness for this step')
                    ops.test('NormDispIncr', 1.0e-8, 1000, 1)
                    ops.algorithm('ModifiedNewton', '-initial')
                    ok = ops.analyze(1, dT)
                    if ok == 0:
                        print('that worked .. back to regular Newton')
                    ops.test('NormDispIncr', 1.0e-12, 10)
                    ops.algorithm('Newton')

                tCurrent = ops.getTime()

            # print a message to say whether the analysis was successful
            if ok == 0:
                print('Transient analysis completed SUCCESSFULLY')
            else:
                print('Transient analysis FAILED')

Code Developed by: |fmk|
