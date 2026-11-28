.. _HHTGeneralized:

HHTGeneralized Integrator
*************************

.. tabs::

   .. tab:: Tcl

      .. function:: integrator HHTGeneralized $rhoInf

      .. function:: integrator HHTGeneralized $alphaI $alphaF $beta $gamma

   .. tab:: Python

      .. code-block:: python

         ops.integrator('HHTGeneralized', rhoInf)
         ops.integrator('HHTGeneralized', alphaI, alphaF, beta, gamma)

.. csv-table:: 
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $rhoInf, |float|, "the spectral radius :math:`\rho_\infty` at an infinite time step, :math:`0 \le \rho_\infty \le 1`; it sets all four parameters (see below)"
   $alphaI, |float|, ":math:`\alpha_I` factor, applied to the inertia forces"
   $alphaF, |float|, ":math:`\alpha_F` factor, applied to the damping and internal forces"
   $beta, |float|, ":math:`\beta` factor"
   $gamma, |float|, ":math:`\gamma` factor"


.. rubric:: Discussion

This command is used to construct a generalized HHT integrator, for a transient analysis. It is an implicit method that uses the Newmark approximations, with the momentum equation evaluated at intermediate points:

.. math::

   R = F_{t+\alpha_F \Delta t}^{ext} - M \ddot U_{t + \alpha_I \Delta t} - C \dot U_{t+\alpha_F \Delta t} - F^{int}(U_{t + \alpha_F \Delta t})

where :math:`U_{t+\alpha \Delta t} = (1-\alpha) U_t + \alpha U_{t+\Delta t}`, and similarly for the velocities and accelerations. It is the same scheme as the :ref:`GeneralizedAlpha <GeneralizedAlphaMethod>` integrator, with :math:`\alpha_I` in place of :math:`\alpha_M`, but it can be defined by a single parameter, the spectral radius :math:`\rho_\infty`, which controls the numerical damping of the high frequency modes: :math:`\rho_\infty = 1` gives no numerical damping, and :math:`\rho_\infty = 0` the most (asymptotic annihilation). With :math:`\rho_\infty`, the parameters are

.. math::

   \alpha_I = \frac{2 - \rho_\infty}{1 + \rho_\infty}, \quad
   \alpha_F = \frac{1}{1 + \rho_\infty}, \quad
   \beta = \frac{1}{(1 + \rho_\infty)^2}, \quad
   \gamma = \frac{1}{2} \frac{3 - \rho_\infty}{1 + \rho_\infty}

which make the method unconditionally stable and second order accurate, with optimal high frequency dissipation.

.. note::

   #. The :math:`\alpha` parameters correspond to :math:`1 + \alpha_{HHT}` of the papers.
   #. :math:`\alpha_I = 1` gives the :ref:`HHT <HilberHughesTaylorMethod>` method, and :math:`\alpha_I = \alpha_F = 1` the :ref:`Newmark` method.
   #. The **HHTGeneralized_TP** integrator takes the same arguments. It uses the HHT form of the time-discrete momentum equation based on the trapezoidal rule, i.e. the internal forces at the intermediate point are :math:`(1-\alpha) F^{int}(U_t) + \alpha F^{int}(U_{t+\Delta t})` rather than :math:`F^{int}(U_{t+\alpha \Delta t})`.
   #. Like Newmark and all the implicit schemes, the unconditional stability of this method applies to linear problems. There are no results showing stability over the wide range of nonlinear problems that potentially exist.

.. admonition:: Example:

   The following example creates an HHTGeneralized integrator with :math:`\rho_\infty` = **0.8**.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            integrator HHTGeneralized 0.8

      .. tab:: Python

         .. code-block:: python

            ops.integrator('HHTGeneralized', 0.8)

Code Developed by: |andreas|
