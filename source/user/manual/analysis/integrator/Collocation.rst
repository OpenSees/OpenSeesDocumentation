.. _Collocation:

Collocation Integrator
**********************

.. tabs::

   .. tab:: Tcl

      .. function:: integrator Collocation $theta <$beta $gamma>

   .. tab:: Python

      .. code-block:: python

         ops.integrator('Collocation', theta, beta, gamma)

.. csv-table:: 
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $theta, |float|, ":math:`\theta` factor, the extension of the time step, :math:`\theta \ge 1`"
   $beta, |float|, ":math:`\beta` factor (optional: default = the optimal value for :math:`\theta`, see below)"
   $gamma, |float|, ":math:`\gamma` factor (optional: default = 0.5)"


.. rubric:: Discussion

This command is used to construct a Collocation integrator, for a transient analysis. The collocation method combines the :ref:`Newmark` and :ref:`Wilson-θ <WilsonTheta>` methods: the Newmark approximations, with parameters :math:`\beta` and :math:`\gamma`, are applied over an extended interval :math:`\theta \Delta t`, equilibrium is enforced at time :math:`t + \theta \Delta t`, and the response at :math:`t + \Delta t` is then interpolated from that at :math:`t + \theta \Delta t`. The effective stiffness is

.. math::

   K^* = K_t + \frac{\gamma}{\beta \theta \Delta t} C + \frac{1}{\beta \theta^2 \Delta t^2} M

For :math:`\gamma = \frac{1}{2}`, the method is second order accurate, and it is unconditionally stable provided

.. math::

   \theta \ge 1, \quad \frac{\theta}{2(\theta + 1)} \ge \beta \ge \frac{2 \theta^2 - 1}{4 (2 \theta^3 - 1)}

If only :math:`\theta` is given, :math:`\gamma = \frac{1}{2}` and :math:`\beta` is computed from a fit to the values that give optimal numerical dissipation for that :math:`\theta`.

.. note::

   #. :math:`\theta = 1` gives the :ref:`Newmark` method.
   #. :math:`\beta = \frac{1}{6}, \gamma = \frac{1}{2}` gives the :ref:`Wilson-θ <WilsonTheta>` method.
   #. :math:`\beta` and :math:`\gamma` must be given together.
   #. Like Newmark and all the implicit schemes, the unconditional stability of this method applies to linear problems. There are no results showing stability over the wide range of nonlinear problems that potentially exist.

.. admonition:: Example:

   The following example creates a Collocation integrator with :math:`\theta` = **1.2**, and the optimal :math:`\beta`. The second is the Wilson-:math:`\theta` method with :math:`\theta` = 1.4.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            integrator Collocation 1.2

            # Wilson-theta
            integrator Collocation 1.4 [expr 1.0/6.0] 0.5

      .. tab:: Python

         .. code-block:: python

            ops.integrator('Collocation', 1.2)

            # Wilson-theta
            ops.integrator('Collocation', 1.4, 1.0/6.0, 0.5)

Code Developed by: |andreas|
