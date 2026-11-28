.. _KrylovNewton:

Krylov-Newton Algorithm
***********************

.. tabs::

   .. tab:: Tcl

      .. function:: algorithm KrylovNewton <-iterate $tangIter> <-increment $tangIncr> <-maxDim $maxDim> <-factorOnce>

   .. tab:: Python

      .. code-block:: python

         ops.algorithm('KrylovNewton', '-iterate', tangIter, '-increment', tangIncr, '-maxDim', maxDim, '-factorOnce')

.. csv-table:: 
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $tangIter, |string|, "tangent to iterate on: **current**, **initial** or **noTangent** (optional: default = current)"
   $tangIncr, |string|, "tangent to increment on: **current**, **initial** or **noTangent** (optional: default = current)"
   $maxDim, |integer|, "maximum number of iterations before the tangent is formed again and the acceleration restarts (optional: default = 3)"
   -factorOnce, |string|, "assemble and factor the increment tangent in the first step, and keep it for all later steps, until the domain changes, e.g. nodes or elements are added or removed (optional). Also accepted as ``-factorIncrementOnce``"


.. rubric:: Discussion

This command is used to construct a KrylovNewton algorithm, which uses a modified Newton method with Krylov subspace acceleration [1]_. The tangent is held fixed for several iterations, as in the :ref:`ModifiedNewton` method, and the information from the previous iterations is used to accelerate convergence.

.. note::

   Krylov-Newton already uses one increment tangent for all the iterations of each step. ``-factorOnce`` keeps that same tangent for the later steps, instead of forming it again at each step. Using ``-increment initial`` with ``-iterate noTangent`` or ``-iterate initial`` turns on ``-factorOnce`` automatically. If ``-factorOnce`` is given without ``-iterate``, OpenSees warns and uses ``-iterate noTangent``. If ``-factorOnce`` conflicts with the ``-iterate`` tangent (e.g. ``-iterate current``), OpenSees warns and turns ``-factorOnce`` off.

.. admonition:: Example:

   The following example creates a KrylovNewton algorithm.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            algorithm KrylovNewton

      .. tab:: Python

         .. code-block:: python

            ops.algorithm('KrylovNewton')

Code Developed by: |mhs|

.. [1] Scott, M.H. and G.L. Fenves, "A Krylov Subspace Accelerated Newton Algorithm: Application to Dynamic Progressive Collapse Simulation of Frames", Journal of Structural Engineering, 136(5), 473-480, 2010.
