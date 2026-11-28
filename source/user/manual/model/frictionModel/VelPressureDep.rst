.. _VelPressureDep:

Velocity and Pressure Dependent Friction
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

This command is used to construct a VelPressureDep friction model object, in which the coefficient of friction depends on both the sliding velocity :math:`v` and the pressure :math:`p = N/A` on the contact area. The coefficient of friction at high velocity decreases with increasing pressure:

.. math::

   \mu_{fast} = \mu_{fast0} - \Delta\mu \tanh\left( \alpha \, p \right)

.. math::

   \mu = \mu_{fast} - \left( \mu_{fast} - \mu_{slow} \right) e^{-a |v|}

where :math:`a` is the transition rate ``$transRate``. If the normal force is zero or tensile, :math:`\mu_{fast} = \mu_{fast0}`.

.. tabs::

   .. tab:: Tcl

      .. function:: frictionModel VelPressureDep $frnTag $muSlow $muFast0 $A $deltaMu $alpha $transRate

   .. tab:: Python

      .. code-block:: python

         ops.frictionModel('VelPressureDep', frnTag, muSlow, muFast0, A, deltaMu, alpha, transRate)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $frnTag, |integer|, unique friction model tag
   $muSlow, |float|, coefficient of friction at low velocity
   $muFast0, |float|, initial coefficient of friction at high velocity (at zero pressure)
   $A, |float|, nominal contact area
   $deltaMu, |float|, pressure parameter calibrated from experimental data
   $alpha, |float|, pressure parameter calibrated from experimental data
   $transRate, |float|, transition rate from low to high velocity

.. admonition:: Example

   A friction model with a coefficient of friction of 0.06 at low velocity, 0.15 at high velocity and zero pressure, a contact area of 0.03, pressure parameters :math:`\Delta\mu` = 0.05 and :math:`\alpha` = 1.0e-7, and a transition rate of 25.0.

   1. **Tcl Code**

   .. code-block:: tcl

      frictionModel VelPressureDep 1 0.06 0.15 0.03 0.05 1.0e-7 25.0

   2. **Python Code**

   .. code-block:: python

      ops.frictionModel('VelPressureDep', 1, 0.06, 0.15, 0.03, 0.05, 1.0e-7, 25.0)

Code Developed by: |andreas| at University of California, Berkeley.
