.. _GeneralizedAlphaMethod:

GeneralizedAlpha Integrator
***************************

.. tabs::

   .. tab:: Tcl

      .. function:: integrator GeneralizedAlpha $alphaM $alphaF <$beta $gamma>

   .. tab:: Python

      .. code-block:: python

         ops.integrator('GeneralizedAlpha', alphaM, alphaF, beta, gamma)

.. csv-table:: 
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $alphaM, |float|, ":math:`\alpha_M` factor"
   $alphaF, |float|, ":math:`\alpha_F` factor"
   $beta, |float|, ":math:`\beta` factor (optional: default = :math:`\frac{1}{4}(1 + \alpha_M - \alpha_F)^2`)"
   $gamma, |float|, ":math:`\gamma` factor (optional: default = :math:`\frac{1}{2} + \alpha_M - \alpha_F`)"


.. rubric:: Discussion

This command is used to construct a Generalized :math:`\alpha` integrator, for a transient analysis. This is an implicit method that, like the :ref:`HHT <HilberHughesTaylorMethod>` method, allows for high frequency energy dissipation and second order accuracy, i.e. :math:`\Delta t^2`. Depending on the choice of parameters, the method can be unconditionally stable.

The same Newmark approximations are used:

.. math::

   U_{t+\Delta t} = U_t + \Delta t \dot U_t + \left[ (0.5 - \beta) \Delta t^2 \right] \ddot U_t + \left[ \beta \Delta t^2 \right] \ddot U_{t+\Delta t}

   \dot U_{t+\Delta t} = \dot U_t + \left[ (1-\gamma)\Delta t \right] \ddot U_t + \left[ \gamma \Delta t \right] \ddot U_{t+\Delta t}

but the time-discrete momentum equation is modified:

.. math::

   R_{t + \alpha_M \Delta t} = F_{t+\Delta t}^{ext} - M \ddot U_{t + \alpha_M \Delta t} - C \dot U_{t+\alpha_F \Delta t} - F^{int}(U_{t + \alpha_F \Delta t})

where the displacements, velocities and accelerations at the intermediate points are given by:

.. math::

   U_{t+ \alpha_F \Delta t} = (1 - \alpha_F) U_t + \alpha_F U_{t + \Delta t}

   \dot U_{t+\alpha_F \Delta t} = (1-\alpha_F) \dot U_t + \alpha_F \dot U_{t + \Delta t}

   \ddot U_{t+\alpha_M \Delta t} = (1-\alpha_M) \ddot U_t + \alpha_M \ddot U_{t + \Delta t}

Following the methods outlined for the :ref:`Newmark` method, linearization of the nonlinear momentum equation results in the following linear equations:

.. math::

   K_{t+\Delta t}^{*i} d U_{t+\Delta t}^{i+1} = R_{t+\Delta t}^i

where

.. math::

   K_{t+\Delta t}^{*i} = \alpha_F K_t + \frac{\alpha_F \gamma}{\beta \Delta t} C_t + \frac{\alpha_M}{\beta \Delta t^2} M

and

.. math::

   R_{t+\Delta t}^i = F_{t + \Delta t}^{ext} - F^{int}(U_{t + \alpha_F \Delta t}^{i}) - C \dot U_{t+\alpha_F \Delta t}^{i} - M \ddot U_{t+ \alpha_M \Delta t}^{i}

The linear equations are used to solve for :math:`U_{t+\alpha_F \Delta t}, \dot U_{t + \alpha_F \Delta t}` and :math:`\ddot U_{t+ \alpha_M \Delta t}`. Once convergence has been achieved, the displacements, velocities and accelerations at time :math:`t + \Delta t` are computed.

.. warning::

   The optional arguments are read in the order :math:`\beta`, then :math:`\gamma`. This is the opposite of the order used by the :ref:`HHT <HilberHughesTaylorMethod>` and :ref:`Newmark` integrators.

.. note::

   #. :math:`\alpha_F` and :math:`\alpha_M` are defined differently than in the paper: we use :math:`\alpha_F = 1 - \alpha_f` and :math:`\alpha_M = 1 - \alpha_m`, where :math:`\alpha_f` and :math:`\alpha_m` are those used in the paper.
   #. :math:`\alpha_M = 1.0, \alpha_F = 1.0` gives the :ref:`Newmark` method, and :math:`\alpha_M = 1.0` the :ref:`HHT <HilberHughesTaylorMethod>` method.
   #. The method is second order accurate provided :math:`\gamma = \frac{1}{2} + \alpha_M - \alpha_F`.
   #. The method is unconditionally stable provided :math:`\alpha_M \ge \alpha_F \ge \frac{1}{2}` and :math:`\beta \ge \frac{1}{4} + \frac{1}{2}(\alpha_M - \alpha_F)`.
   #. The default values of :math:`\beta` and :math:`\gamma` ensure the method is unconditionally stable and second order accurate, and that high frequency dissipation is maximized.
   #. :math:`\beta` and :math:`\gamma` must be given together.
   #. Like Newmark and all the implicit schemes, the unconditional stability of this method applies to linear problems. There are no results showing stability over the wide range of nonlinear problems that potentially exist. Experience indicates that the time step for implicit schemes in nonlinear analyses can be much greater than that for explicit schemes.

.. admonition:: Example:

   The following example creates a GeneralizedAlpha integrator with :math:`\alpha_M = 1.0` and :math:`\alpha_F = 0.8`, and the default :math:`\beta` and :math:`\gamma`.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            integrator GeneralizedAlpha 1.0 0.8

      .. tab:: Python

         .. code-block:: python

            ops.integrator('GeneralizedAlpha', 1.0, 0.8)

Code Developed by: |fmk|
