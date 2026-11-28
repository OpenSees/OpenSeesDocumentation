.. _HHTExplicit:

HHTExplicit and HHTGeneralizedExplicit Integrators
**************************************************

.. tabs::

   .. tab:: Tcl

      .. function:: integrator HHTExplicit $alpha <$gamma> <-updateElemDisp>

      .. function:: integrator HHTGeneralizedExplicit $rhoB $alphaF <-updateElemDisp>

      .. function:: integrator HHTGeneralizedExplicit $alphaI $alphaF $beta $gamma <-updateElemDisp>

   .. tab:: Python

      .. code-block:: python

         ops.integrator('HHTExplicit', alpha, gamma, '-updateElemDisp')
         ops.integrator('HHTGeneralizedExplicit', rhoB, alphaF, '-updateElemDisp')
         ops.integrator('HHTGeneralizedExplicit', alphaI, alphaF, beta, gamma, '-updateElemDisp')

.. csv-table:: 
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $alpha, |float|, ":math:`\alpha` factor, as for :ref:`HHT <HilberHughesTaylorMethod>`"
   $gamma, |float|, ":math:`\gamma` factor (HHTExplicit: optional, default = 0.5)"
   $rhoB, |float|, "the spectral radius :math:`\rho_b` at the bifurcation point, :math:`0 \le \rho_b \le 1`; with $alphaF it sets the other parameters"
   $alphaI, |float|, ":math:`\alpha_I` factor, applied to the inertia forces"
   $alphaF, |float|, ":math:`\alpha_F` factor, applied to the damping and internal forces"
   $beta, |float|, ":math:`\beta` factor"
   -updateElemDisp, |string|, "update the element displacements at the end of each step, i.e. at time :math:`t + \Delta t`, before the domain is committed (optional)"


.. rubric:: Discussion

These commands are used to construct explicit versions of the :ref:`HHT <HilberHughesTaylorMethod>` and :ref:`HHTGeneralized` integrators, for a transient analysis. In **HHTExplicit**, :math:`\beta = 0`, so the displacements at :math:`t + \Delta t` are known explicitly from the state at time :math:`t`, and only the accelerations are solved for. As the displacements, and so the internal forces, do not change during the step, no iteration is needed.

**HHTGeneralizedExplicit** is the explicit form of the generalized scheme. With :math:`\rho_b` and :math:`\alpha_F`, the parameters are

.. math::

   \alpha_I = \frac{2 - \rho_b}{1 + \rho_b}, \quad
   \gamma = \frac{1}{2} + \alpha_I - \alpha_F

and :math:`\beta` is set to the value that gives optimal numerical dissipation for these.

.. note::

   #. Use them with the :ref:`LinearAlgorithm` algorithm.
   #. As explicit methods, they are only conditionally stable: the time step must be smaller than a critical value that depends on the highest frequency of the model.
   #. The **HHTExplicit_TP** and **HHTGeneralizedExplicit_TP** integrators take the same numerical arguments, but not **-updateElemDisp**. They use the HHT form of the momentum equation based on the trapezoidal rule.

.. admonition:: Example:

   The following example creates an HHTExplicit integrator with an :math:`\alpha` of **0.9**, and an HHTGeneralizedExplicit integrator with :math:`\rho_b` = **0.8** and :math:`\alpha_F` = **0.9**.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            algorithm Linear
            integrator HHTExplicit 0.9

            # or
            integrator HHTGeneralizedExplicit 0.8 0.9

      .. tab:: Python

         .. code-block:: python

            ops.algorithm('Linear')
            ops.integrator('HHTExplicit', 0.9)

            # or
            ops.integrator('HHTGeneralizedExplicit', 0.8, 0.9)

Code Developed by: |andreas|
