.. _MinimumUnbalancedDisplacementNorm:

MinUnbalDispNorm Integrator
***************************

.. tabs::

   .. tab:: Tcl

      .. function:: integrator MinUnbalDispNorm $dLambda11 <$Jd $minLambda $maxLambda> <-det>

   .. tab:: Python

      .. code-block:: python

         ops.integrator('MinUnbalDispNorm', dLambda11, Jd, minLambda, maxLambda, '-det')

.. csv-table:: 
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $dLambda11, |float|, "the load factor increment at the first iteration of the first step"
   $Jd, |integer|, "the number of iterations the user would like the algorithm to take to converge; the first load factor increment of a step is adjusted by the ratio of this number to the number taken in the previous step (optional: default = 1)"
   $minLambda, |float|, "the minimum first load factor increment (optional: default = $dLambda11)"
   $maxLambda, |float|, "the maximum first load factor increment (optional: default = $dLambda11)"
   -det, |string|, "use the sign of the determinant of the tangent to decide the sign of the load factor increment, instead of the sign in the previous step (optional; also -determinant)"


.. rubric:: Discussion

This command is used to construct a MinUnbalDispNorm integrator, for a static analysis. In this method the load factor increment at each iteration after the first is chosen to minimize the norm of the unbalanced displacements, i.e. the displacement increment. Like :ref:`ArcLengthControl`, it can trace the response past limit points, including snap-through and snap-back, without the need to choose a degree-of-freedom to control.

The load factor increment at the first iteration of step :math:`i`, :math:`d\lambda_{1,i}`, is related to that of the previous step, :math:`d\lambda_{1,i-1}`, and the number of iterations taken in the previous step, :math:`J_{i-1}`, by

.. math::

   d\lambda_{1,i} = \max \left( \lambda_{min}, \min \left( \lambda_{max}, \frac{J_d}{J_{i-1} d\lambda_{1,i-1} \right) \right)

.. note::

   #. The three optional numerical arguments must be given together.
   #. By default the sign of the first load factor increment is that of the previous step, so the load continues to decrease after a limit point. With **-det**, the sign is changed when the sign of the determinant of the tangent changes. Only the **ProfileSPD** and **Diagonal** systems compute the determinant (see :ref:`system`).

.. admonition:: Example:

   The following example creates a MinUnbalDispNorm integrator with a first load factor increment of **0.01**.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            integrator MinUnbalDispNorm 0.01

      .. tab:: Python

         .. code-block:: python

            ops.integrator('MinUnbalDispNorm', 0.01)

Code Developed by: |fmk|
