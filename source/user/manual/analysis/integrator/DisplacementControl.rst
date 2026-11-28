.. _DisplacementControl:

DisplacementControl Integrator
******************************

.. tabs::

   .. tab:: Tcl

      .. function:: integrator DisplacementControl $nodeTag $dof $dU <$numIter $dUmin $dUmax> <-initial>

   .. tab:: Python

      .. code-block:: python

         ops.integrator('DisplacementControl', nodeTag, dof, dU, numIter, dUmin, dUmax, '-initial')

.. csv-table:: 
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $nodeTag, |integer|, tag of the node whose response controls the solution
   $dof, |integer|, "degree-of-freedom at the node, 1 through ndf"
   $dU, |float|, "the displacement increment :math:`\Delta U_{dof}` at each step"
   $numIter, |integer|, "the number of iterations the user would like the algorithm to take to converge; the step size is adjusted by the ratio of this number to the number taken in the previous step (optional: default = 1)"
   $dUmin, |float|, "the minimum displacement increment (optional: default = $dU)"
   $dUmax, |float|, "the maximum displacement increment (optional: default = $dU)"
   -initial, |string|, "use the initial stiffness, instead of the current one, to compute the load factor increment (optional)"


.. rubric:: Discussion

This command is used to construct a DisplacementControl integrator, for a static analysis. At each step, the integrator determines the load factor (time) increment that gives the prescribed displacement increment :math:`\Delta U_{dof}` at the specified degree-of-freedom of the node. As the load factor can decrease, as well as increase, displacement control can trace the response past a limit point, e.g. into the softening branch of a pushover curve.

The governing equation at :math:`t + \Delta t` is

.. math::

   R(U_{t+\Delta t}, \lambda_{t+\Delta t}) = \lambda_{t+\Delta t} F^{ext} - F(U_{t+\Delta t}) = 0

where :math:`F(U_{t+\Delta t})` are the internal forces, which are a function of the displacements :math:`U_{t+\Delta t}`, :math:`F^{ext}` is the set of reference loads and :math:`\lambda` is the load factor. Linearizing the equation gives

.. math::

   K_{t+\Delta t}^{*i} \Delta U_{t+\Delta t}^{i+1} = \left( \lambda^i_{t+\Delta t} + \Delta \lambda^i \right) F^{ext} - F(U^i_{t+\Delta t})

These are :math:`n` equations in :math:`n+1` unknowns, the displacement increments and the load factor increment, so an additional equation is needed. For displacement control, it is the constraint that the displacement increment in the step at the controlled degree-of-freedom is

.. math::

   \Delta U_{dof} = dU

As for :ref:`LoadControl`, the optional arguments are used to change the step size during the analysis:

.. math::

   \Delta U_{dof,n} = \max \left( \Delta U_{min}, \min \left( \Delta U_{max}, \frac{numIter}{lastNumIter} \Delta U_{dof,n-1} \right) \right)

.. note::

   #. The node must exist when the command is given.
   #. The three optional arguments must be given together.
   #. The loads to be scaled, :math:`F^{ext}`, are those in the active load patterns. Usually these use a **Linear** time series. If there are no active loads, the load factor cannot be determined.
   #. Displacement control fails at a point where the controlled displacement itself reverses, e.g. snap-back. Use :ref:`ArcLengthControl` or :ref:`MinimumUnbalancedDisplacementNorm` instead.

.. admonition:: Example:

   The following example creates a DisplacementControl integrator that, at each step, seeks a displacement increment of **0.1** in the **2** direction at node **1**, then performs **50** steps, to a displacement of **5.0**.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            integrator DisplacementControl 1 2 0.1
            analyze 50

      .. tab:: Python

         .. code-block:: python

            ops.integrator('DisplacementControl', 1, 2, 0.1)
            ops.analyze(50)

Code Developed by: |fmk|
