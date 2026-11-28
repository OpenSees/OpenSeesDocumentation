.. _CentralDifference:

CentralDifference Integrator
****************************

.. tabs::

   .. tab:: Tcl

      .. function:: integrator CentralDifference

   .. tab:: Python

      .. code-block:: python

         ops.integrator('CentralDifference')


.. rubric:: Discussion

This command is used to construct a Central Difference integrator, for a transient analysis. The central difference approximations for velocity and acceleration are:

.. math::

   \dot U_t = \frac{U_{t+\Delta t} - U_{t-\Delta t}}{2 \Delta t}

   \ddot U_t = \frac{U_{t+\Delta t} - 2 U_t + U_{t-\Delta t}}{\Delta t^2}

In the Central Difference method the displacements at time :math:`t+\Delta t` are determined by considering the equilibrium equation for the finite element system in motion at time :math:`t`:

.. math::

   M \ddot U_t + C \dot U_t + K U_t = R_t

which, using the above two expressions, becomes:

.. math::

   \left( \frac{1}{\Delta t^2} M + \frac{1}{2 \Delta t} C \right) U_{t+\Delta t} = R_t - \left(K - \frac{2}{\Delta t^2}M \right) U_t - \left(\frac{1}{\Delta t^2}M - \frac{1}{2 \Delta t} C \right) U_{t-\Delta t}

.. note::

   #. As the calculation of :math:`U_{t+\Delta t}` is based on the equilibrium equation at time :math:`t`, the method is an explicit integration method. Use it with the :ref:`LinearAlgorithm` algorithm.
   #. For stability, :math:`\frac{\Delta t}{T_n} < \frac{1}{\pi}`, where :math:`T_n` is the smallest period of the model.
   #. If there is no damping, i.e. :math:`C = 0`, and the mass matrix is diagonal, the :ref:`Diagonal <systemDiagonal>` system can, and should, be used.
   #. Every degree-of-freedom must have mass, or the matrix will be singular.

.. admonition:: Example:

   The following example creates a CentralDifference integrator.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            integrator CentralDifference

      .. tab:: Python

         .. code-block:: python

            ops.integrator('CentralDifference')

Code Developed by: |fmk|
