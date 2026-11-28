.. _ExplicitBathe:

ExplicitBathe Integrator
************************

.. tabs::

   .. tab:: Tcl

      .. function:: integrator ExplicitBathe $p <$flag> <-lnvd $alphaLnvd>

   .. tab:: Python

      .. code-block:: python

         ops.integrator('ExplicitBathe', p, flag, '-lnvd', alphaLnvd)

.. csv-table:: 
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $p, |float|, "damping parameter, :math:`0 < p < 1`, typically 0.54"
   $flag, |integer|, "if 1, compute the critical time step (optional: default = 0)"
   $alphaLnvd, |float|, "local non-viscous damping coefficient, :math:`0 \le \alpha < 1`, for pseudo-static analysis: the acceleration at each equation is reduced by :math:`\alpha \left| a \right|` in the direction of the velocity (optional: default = 0, i.e. no local damping)"


.. rubric:: Discussion

This command is used to construct an ExplicitBathe integrator [Noh2013]_, for a transient analysis. It is a two-step explicit integration scheme with built-in numerical damping. The method performs two sub-steps per time step:

1. First step: :math:`t \rightarrow t + p\Delta t`
2. Second step: :math:`t + p\Delta t \rightarrow t + \Delta t`

The integration coefficients are computed from the damping parameter p:

.. math::

   q_1 = \frac{1 - 2p}{2p(1-p)}

   q_2 = 0.5 - p \cdot q_1

   q_0 = -q_1 - q_2 + 0.5

The method offers enhanced stability compared to standard central difference, with a critical time step approximately twice as large. The parameter p controls numerical damping, with higher values providing more damping but reduced accuracy.

.. note::

   #. The method is second order accurate and explicit. Use it with the :ref:`LinearAlgorithm` algorithm.
   #. Only the mass matrix is assembled; no tangent stiffness matrix is required.
   #. The critical time step is approximately twice that of the central difference method.
   #. For stability, :math:`\Delta t \leq \frac{2}{\omega_{max}}`.
   #. Typical values of :math:`p` are 0.54 to 0.95, for optimal numerical damping.
   #. The **-lnvd** local damping is the "simple" law of the :ref:`ExplicitDifferenceStatic` integrator.

.. admonition:: Example:

   The following example creates an ExplicitBathe integrator with :math:`p` = **0.54**.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            integrator ExplicitBathe 0.54

      .. tab:: Python

         .. code-block:: python

            ops.integrator('ExplicitBathe', 0.54)

.. [Noh2013] Noh, G., & Bathe, K.J. (2013). "An explicit time integration scheme for the analysis of wave propagations." Computers & Structures, 129, 178-193.

Code Developed by: |jaabell|
