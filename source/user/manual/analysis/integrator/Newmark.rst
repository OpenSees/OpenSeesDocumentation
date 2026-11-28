.. _Newmark:

Newmark Integrator
******************

.. tabs::

   .. tab:: Tcl

      .. function:: integrator Newmark $gamma $beta <-form $form>

   .. tab:: Python

      .. code-block:: python

         ops.integrator('Newmark', gamma, beta, '-form', form)

.. csv-table:: 
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $gamma, |float|, ":math:`\gamma` factor"
   $beta, |float|, ":math:`\beta` factor"
   $form, |string|, "the unknowns of the linearized system: **D** displacements, **V** velocities or **A** accelerations (optional: default = D)"


.. rubric:: Discussion

This command is used to construct a Newmark integrator, for a transient analysis. The Newmark method [Newmark1959]_ is a one step implicit method for solving the transient problem, represented by the residual of the momentum equation:

.. math::

   R_{t + \Delta t} = F_{t+\Delta t}^{ext} - M \ddot U_{t + \Delta t} - C \dot U_{t + \Delta t} - F^{int}(U_{t + \Delta t})

Using the Taylor series approximation of :math:`U_{t+\Delta t}` and :math:`\dot U_{t+\Delta t}`:

.. math::

   U_{t+\Delta t} = U_t + \Delta t \dot U_t + \frac{\Delta t^2}{2} \ddot U_t + \frac{\Delta t^3}{6} \dddot U_t + \cdots

   \dot U_{t+\Delta t} = \dot U_t + \Delta t \ddot U_t + \frac{\Delta t^2}{2} \dddot U_t + \cdots

Newmark truncated these using the following:

.. math::

   U_{t+\Delta t} = U_t + \Delta t \dot U_t + \frac{\Delta t^2}{2} \ddot U_t + \beta {\Delta t^3} \dddot U

   \dot U_{t + \Delta t} = \dot U_t + \Delta t \ddot U_t + \gamma \Delta t^2 \dddot U

in which he assumed linear acceleration within a time step, i.e.

.. math::

   \dddot U = \frac{\ddot U_{t+\Delta t} - \ddot U_t}{\Delta t}

which results in the following expressions:

.. math::

   U_{t+\Delta t} = U_t + \Delta t \dot U_t + \left[ (0.5 - \beta) \Delta t^2 \right] \ddot U_t + \left[ \beta \Delta t^2 \right] \ddot U_{t+\Delta t}

   \dot U_{t+\Delta t} = \dot U_t + \left[ (1-\gamma)\Delta t \right] \ddot U_t + \left[ \gamma \Delta t \right] \ddot U_{t+\Delta t}

The parameters :math:`\beta` and :math:`\gamma` control both the stability of the method and the amount of numerical damping it introduces. For :math:`\gamma=\frac{1}{2}` there is no numerical damping; for :math:`\gamma > \frac{1}{2}` numerical damping is introduced. Two well known and commonly used cases are:

* **Average Acceleration Method**: :math:`\gamma=\frac{1}{2}, \beta = \frac{1}{4}`, unconditionally stable.
* **Linear Acceleration Method**: :math:`\gamma=\frac{1}{2}, \beta = \frac{1}{6}`, conditionally stable.

The linearization of the Newmark equations gives:

.. math::

   dU_{t+\Delta t}^{i+1} = \beta \Delta t^2 d \ddot U_{t+\Delta t}^{i+1}

   d \dot U_{t+\Delta t}^{i+1} = \gamma \Delta t d \ddot U_{t+\Delta t}^{i+1}

which gives the update formulae, when the displacement increment is the unknown in the linearized system, as:

.. math::

   U_{t+\Delta t}^{i+1} = U_{t+\Delta t}^i + dU_{t+\Delta t}^{i+1}

   \dot U_{t+\Delta t}^{i+1} = \dot U_{t+\Delta t}^i + \frac{\gamma}{\beta \Delta t}dU_{t+\Delta t}^{i+1}

   \ddot U_{t+\Delta t}^{i+1} = \ddot U_{t+\Delta t}^i + \frac{1}{\beta \Delta t^2}dU_{t+\Delta t}^{i+1}

The linearization of the momentum equation, with the displacements as the unknowns, gives the linear equation:

.. math::

   K_{t+\Delta t}^{*i} dU_{t+\Delta t}^{i+1} = R_{t+\Delta t}^i

where

.. math::

   K_{t+\Delta t}^{*i} = K_t + \frac{\gamma}{\beta \Delta t} C_t + \frac{1}{\beta \Delta t^2} M

and

.. math::

   R_{t+\Delta t}^i = F_{t + \Delta t}^{ext} - F^{int}(U_{t + \Delta t}^{i}) - C \dot U_{t+\Delta t}^{i} - M \ddot U_{t+ \Delta t}^{i}

.. note::

   #. The method is unconditionally stable for :math:`2 \beta \ge \gamma \ge \frac{1}{2}`.
   #. The method is second order accurate if and only if :math:`\gamma = \frac{1}{2}`.
   #. :math:`\gamma > \frac{1}{2}` results in numerical damping proportional to :math:`\gamma - \frac{1}{2}`.
   #. If the accelerations are the unknowns (**-form A**) and :math:`\beta = 0`, the formulation is the fast, but conditionally stable, explicit Central Difference method. Otherwise the method is implicit and requires an iterative solution.

.. admonition:: Example:

   The following example creates a Newmark integrator using the average acceleration method.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            integrator Newmark 0.5 0.25

      .. tab:: Python

         .. code-block:: python

            ops.integrator('Newmark', 0.5, 0.25)

.. [Newmark1959] Newmark, N.M. "A Method of Computation for Structural Dynamics" ASCE Journal of Engineering Mechanics Division, Vol 85. No EM3, 1959.

Code Developed by: |fmk|
