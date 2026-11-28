.. _ExplicitDifference:

ExplicitDifference Integrator
*****************************

.. tabs::

   .. tab:: Tcl

      .. function:: integrator ExplicitDifference

   .. tab:: Python

      .. code-block:: python

         ops.integrator('ExplicitDifference')


.. rubric:: Discussion

This command is used to construct an Explicit Difference integrator, for a transient analysis. It is an explicit central difference scheme in which the velocities are stored at half time steps; only the mass matrix is used to solve for the accelerations at each step, and no stiffness matrix is formed.

.. note::

   #. Use it with the :ref:`LinearAlgorithm` algorithm.
   #. There must be no zero term on the diagonal of the mass matrix.
   #. If the mass matrix is lumped, the equations are uncoupled, and the :ref:`Diagonal <systemDiagonal>` system should be used.
   #. For stability, :math:`\Delta t \leq \left( \sqrt{\xi^2 +1} - \xi \right) \frac{2}{\omega}`, where :math:`\omega` is the highest natural frequency and :math:`\xi` the damping ratio in that mode.
   #. With Rayleigh damping, the damping ratio of the high modes is overestimated, and the critical time step is much smaller. Modal damping is therefore better suited to this method.
   #. **Explicitdifference** is accepted as another name in Tcl.

.. admonition:: Example:

   The following example creates an ExplicitDifference integrator.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            integrator ExplicitDifference

      .. tab:: Python

         .. code-block:: python

            ops.integrator('ExplicitDifference')

Code Developed by: |fmk|
