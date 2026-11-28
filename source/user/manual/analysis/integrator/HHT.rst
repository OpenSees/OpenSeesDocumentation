.. _HilberHughesTaylorMethod:

HHT Integrator
**************

.. tabs::

   .. tab:: Tcl

      .. function:: integrator HHT $alpha <$gamma $beta>

   .. tab:: Python

      .. code-block:: python

         ops.integrator('HHT', alpha, gamma, beta)

.. csv-table:: 
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $alpha, |float|, ":math:`\alpha` factor"
   $gamma, |float|, ":math:`\gamma` factor (optional: default = :math:`\frac{3}{2} - \alpha`)"
   $beta, |float|, ":math:`\beta` factor (optional: default = :math:`\frac{(2 - \alpha)^2}{4}`)"


.. rubric:: Discussion

This command is used to construct a Hilber-Hughes-Taylor (HHT) integrator, for a transient analysis. This is an implicit method that allows for energy dissipation and second order accuracy, which is not possible with the regular Newmark method. Depending on the choice of parameters, the method can be unconditionally stable.

The HHT method (sometimes called the :math:`\alpha` method) is a one step implicit method, which attempts to increase the amount of numerical damping without degrading the order of accuracy. The same Newmark approximations are used:

.. math::

   U_{t+\Delta t} = U_t + \Delta t \dot U_t + \left[ (0.5 - \beta) \Delta t^2 \right] \ddot U_t + \left[ \beta \Delta t^2 \right] \ddot U_{t+\Delta t}

   \dot U_{t+\Delta t} = \dot U_t + \left[ (1-\gamma)\Delta t \right] \ddot U_t + \left[ \gamma \Delta t \right] \ddot U_{t+\Delta t}

but the time-discrete momentum equation is modified:

.. math::

   R_{t + \alpha \Delta t} = F_{t+\Delta t}^{ext} - M \ddot U_{t + \Delta t} - C \dot U_{t+\alpha \Delta t} - F^{int}(U_{t + \alpha \Delta t})

where the displacements and velocities at the intermediate point are given by:

.. math::

   U_{t+ \alpha \Delta t} = (1 - \alpha) U_t + \alpha U_{t + \Delta t}

   \dot U_{t+\alpha \Delta t} = (1-\alpha) \dot U_t + \alpha \dot U_{t + \Delta t}

Following the methods outlined for the :ref:`Newmark` method, linearization of the nonlinear momentum equation results in the following linear equations:

.. math::

   K_{t+\Delta t}^{*i} d U_{t+\Delta t}^{i+1} = R_{t+\Delta t}^i

where

.. math::

   K_{t+\Delta t}^{*i} = \alpha K_t + \frac{\alpha \gamma}{\beta \Delta t} C_t + \frac{1}{\beta \Delta t^2} M

and

.. math::

   R_{t+\Delta t}^i = F_{t + \Delta t}^{ext} - F^{int}(U_{t + \alpha \Delta t}^{i}) - C \dot U_{t+\alpha \Delta t}^{i} - M \ddot U_{t+ \Delta t}^{i}

The linear equations are used to solve for :math:`U_{t+\alpha \Delta t}, \dot U_{t + \alpha \Delta t}` and :math:`\ddot U_{t+\Delta t}`. Once convergence has been achieved, the displacements and velocities at time :math:`t + \Delta t` are computed.

.. note::

   #. :math:`\alpha` is defined differently than in the paper: we use :math:`\alpha = 1 + \alpha_{HHT}`, where :math:`\alpha_{HHT}` is that used in the paper.
   #. :math:`\alpha = 1.0` corresponds to the :ref:`Newmark` method.
   #. :math:`\alpha` should be between 0.67 and 1.0. The smaller :math:`\alpha`, the greater the numerical damping.
   #. The default values of :math:`\gamma` and :math:`\beta` ensure the method is second order accurate, and unconditionally stable when :math:`\frac{2}{3} \le \alpha \le 1.0`.
   #. :math:`\gamma` and :math:`\beta` must be given together.
   #. The **HHT_TP** integrator takes the same arguments. It uses the HHT form of the momentum equation based on the trapezoidal rule, i.e. the internal forces at the intermediate point are :math:`(1-\alpha) F^{int}(U_t) + \alpha F^{int}(U_{t+\Delta t})` rather than :math:`F^{int}(U_{t+\alpha \Delta t})`.
   #. See also :ref:`HHTGeneralized`, and the explicit :ref:`HHTExplicit` integrators.
   #. Like Newmark and all the implicit schemes, the unconditional stability of this method applies to linear problems. There are no results showing stability over the wide range of nonlinear problems that potentially exist. Experience indicates that the time step for implicit schemes in nonlinear analyses can be much greater than that for explicit schemes.

.. admonition:: Example:

   The following example creates an HHT integrator with an :math:`\alpha` of **0.9**, and the default :math:`\gamma` and :math:`\beta`.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            integrator HHT 0.9

      .. tab:: Python

         .. code-block:: python

            ops.integrator('HHT', 0.9)

Code Developed by: |fmk|
