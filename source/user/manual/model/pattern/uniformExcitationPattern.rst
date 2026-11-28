.. _uniformExcitation:

UniformExcitation Pattern
*************************

This command is used to construct a UniformExcitation load pattern, which applies the same ground acceleration in one direction to all supports of the model, e.g. for an earthquake analysis. The pattern does not contain any loads or constraints given by the user. Instead, at each time step it applies an inertia force at every degree-of-freedom with mass, computed from the mass of the model and the ground acceleration.

.. tabs::

   .. tab:: Tcl

      .. function:: pattern UniformExcitation $patternTag $dir -accel $tsTag <-vel0 $vel0> <-fact $cFactor>

   .. tab:: Python

      .. code-block:: python

         ops.pattern('UniformExcitation', patternTag, dir, '-accel', tsTag, '-vel0', vel0, '-fact', cFactor)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $patternTag, |integer|, unique tag among load patterns
   $dir, |integer|, "direction in which the ground motion acts: 1, 2 or 3 for the global X, Y or Z direction (see note 4 for rotations)"
   $tsTag, |integer|, tag of the :ref:`timeSeries` giving the ground acceleration history
   $vel0, |float|, "initial velocity given to all nodes, in direction **$dir** (optional: default = 0.0)"
   $cFactor, |float|, factor applied to the ground acceleration (optional: default = 1.0)

The loads applied are the inertia forces:

.. math::

   P(t) = - c_{Factor} \, M \, r \, \ddot{u}_g(t)

where :math:`M` is the mass matrix of the model, :math:`\ddot{u}_g(t)` is the ground acceleration obtained from the time series, and :math:`r` is a vector with a **1** for every degree-of-freedom in direction **$dir** and **0** for all others.

.. warning::

   The responses obtained at the nodes for this type of excitation are **RELATIVE** to the ground, not the absolute values obtained from a :ref:`MultipleSupport pattern <multisupportExcitation>`. This is a consequence of the equation of motion being solved:

   .. math::

      M \ddot{U} + C \dot{U} + K U = P(t) = - c_{Factor} \, M \, r \, \ddot{u}_g(t)

   in which :math:`U` is the displacement of the nodes relative to the ground. To record **absolute** (total) accelerations, use the ``-timeSeries`` option of the :ref:`nodeRecorder`, which adds the ground acceleration from the time series to the recorded relative acceleration.

.. note::

   #. The supports of the model must be fixed, with :ref:`fix`, in direction **$dir**. Their relative displacement is then zero, i.e. they move with the ground.
   #. The forces are proportional to mass, so the model must have mass, given with the :ref:`node` or :ref:`mass <mass>` commands or by the elements. Degrees-of-freedom with no mass receive no load.
   #. To apply ground motions in more than one direction, e.g. two horizontal components, create one UniformExcitation pattern for each direction.
   #. **$dir** can also be a rotational direction: 3 in a 2d model (ndf = 3), and 4, 5 or 6 in a 3d model (ndf = 6). The ground motion is then a rotation about the origin, so nodes away from the origin also receive translational inertia forces.
   #. **-vel0** sets the initial velocity of all nodes that are not fixed in direction **$dir**.
   #. The command also accepts ``-vel`` and ``-disp`` time series, and ``-int`` to choose how they are integrated, but only the ``-accel`` series produces loads. A pattern given only a velocity or displacement series applies no load.

.. admonition:: Example:

   The following example creates a **UniformExcitation** pattern with tag **2** acting in the **1** (X) direction. The ground acceleration comes from the :ref:`pathTimeSeries` with tag **3**, created from the file ``elCentro.dat`` with a time step of **0.02**. The record is in units of g, so a factor of **g** = **386.1** in/sec² is used to convert it.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            set g 386.1
            timeSeries Path 3 -dt 0.02 -filePath elCentro.dat -factor $g
            pattern UniformExcitation 2 1 -accel 3

      .. tab:: Python

         .. code-block:: python

            g = 386.1
            ops.timeSeries('Path', 3, '-dt', 0.02, '-filePath', 'elCentro.dat', '-factor', g)
            ops.pattern('UniformExcitation', 2, 1, '-accel', 3)

Code Developed by: |fmk|
