.. _ArcLengthControl:

ArcLength Integrator
********************

.. tabs::

   .. tab:: Tcl

      .. function:: integrator ArcLength $s <$alpha>

   .. tab:: Python

      .. code-block:: python

         ops.integrator('ArcLength', s, alpha)

.. csv-table:: 
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $s, |float|, "the arc length :math:`s`"
   $alpha, |float|, "a scaling factor :math:`\alpha` on the reference loads (optional: default = 1.0)"


.. rubric:: Discussion

This command is used to construct an ArcLength integrator, for a static analysis. In an analysis step with arc-length control, the load factor increment :math:`\Delta \lambda` and the displacement increments :math:`\Delta U` in the step are determined such that, as well as the equilibrium equations, the constraint equation

.. math::

   \Delta U^T \Delta U + \alpha^2 \Delta \lambda^2 = s^2

is satisfied. As the load factor can decrease, as well as increase, the method can trace the response past limit points, including snap-through and snap-back.

The scaling factor :math:`\alpha` gives the load factor term a weight comparable to that of the displacements, which depend on the units used. With :math:`\alpha = 0`, the constraint is on the displacements only.

.. note::

   #. The loads scaled by :math:`\lambda` are those in the active load patterns, usually with a **Linear** time series.
   #. The arc length is fixed for the whole analysis. If convergence fails, reduce :math:`s`.

.. admonition:: Example:

   The following example creates an ArcLength integrator with an arc length of **0.1** and an :math:`\alpha` of **1.0**.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            integrator ArcLength 0.1 1.0

      .. tab:: Python

         .. code-block:: python

            ops.integrator('ArcLength', 0.1, 1.0)

Code Developed by: |fmk|
