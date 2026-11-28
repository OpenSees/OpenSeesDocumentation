.. _BFGS:

BFGS Algorithm
**************

.. tabs::

   .. tab:: Tcl

      .. function:: algorithm BFGS <-initial> <-secant> <-count $count>

   .. tab:: Python

      .. code-block:: python

         ops.algorithm('BFGS', '-initial', '-secant', '-count', count)

.. csv-table:: 
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   -initial, |string|, "use the initial stiffness instead of the current tangent (optional)"
   -secant, |string|, "use the current secant stiffness instead of the current tangent (optional)"
   $count, |integer|, "number of iterations within a step before a new tangent is formed (optional: default = 10)"


.. rubric:: Discussion

This command is used to construct a BFGS (Broyden-Fletcher-Goldfarb-Shanno) algorithm, for symmetric systems, which performs successive rank-two updates of the tangent formed at the first iteration of the step. Like the :ref:`ModifiedNewton` method it avoids forming and factoring a new tangent at every iteration, but it uses the results of the previous iterations to improve the approximation of the tangent.

.. note::

   The number of iterations is given with **-count**. A number given on its own, e.g. ``algorithm BFGS 20``, is ignored.

.. admonition:: Example:

   The following example creates a BFGS algorithm that forms a new tangent every **20** iterations.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            algorithm BFGS -count 20

      .. tab:: Python

         .. code-block:: python

            ops.algorithm('BFGS', '-count', 20)

Code Developed by: |fmk|
