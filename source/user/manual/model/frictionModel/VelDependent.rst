.. _VelDependent:

Velocity Dependent Friction
^^^^^^^^^^^^^^^^^^^^^^^^^^^

This command is used to construct a VelDependent friction model object. It is useful for modeling the behavior of PTFE or PTFE-like materials sliding on a stainless steel surface. For a detailed presentation on the velocity dependence of such interfaces please refer to [ConstantinouEtAl1999]_. The coefficient of friction is

.. math::

   \mu = \mu_{fast} - \left( \mu_{fast} - \mu_{slow} \right) e^{-a |v|}

where :math:`v` is the sliding velocity and :math:`a` is the transition rate ``$transRate``.

.. tabs::

   .. tab:: Tcl

      .. function:: frictionModel VelDependent $frnTag $muSlow $muFast $transRate

   .. tab:: Python

      .. code-block:: python

         ops.frictionModel('VelDependent', frnTag, muSlow, muFast, transRate)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $frnTag, |integer|, unique friction model tag
   $muSlow, |float|, coefficient of friction at low velocity
   $muFast, |float|, coefficient of friction at high velocity
   $transRate, |float|, transition rate from low to high velocity (units of time/length)

.. admonition:: Example

   A velocity dependent friction model with coefficients of friction of 0.06 at low velocity and 0.12 at high velocity, and a transition rate of 25.0 s/m.

   1. **Tcl Code**

   .. code-block:: tcl

      frictionModel VelDependent 1 0.06 0.12 25.0

   2. **Python Code**

   .. code-block:: python

      ops.frictionModel('VelDependent', 1, 0.06, 0.12, 25.0)

Code Developed by: |andreas| at University of California, Berkeley.

.. [ConstantinouEtAl1999] Constantinou, M.C., Tsopelas, P., Kasalanati, A., and Wolff, E.D. (1999). "Property modification factors for seismic isolation bearings." Report MCEER-99-0012, Multidisciplinary Center for Earthquake Engineering Research, State University of New York at Buffalo.
