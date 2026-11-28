.. _SecantNewton:

Secant Newton Algorithm
***********************

.. tabs::

   .. tab:: Tcl

      .. function:: algorithm SecantNewton <-iterate $tangIter> <-increment $tangIncr> <-maxDim $maxDim> <-numTerms $numTerms> <-cutOut $R1 $R2> <-factorOnce>

   .. tab:: Python

      .. code-block:: python

         ops.algorithm('SecantNewton', '-iterate', tangIter, '-increment', tangIncr, '-maxDim', maxDim, '-numTerms', numTerms, '-cutOut', R1, R2, '-factorOnce')

.. csv-table:: 
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $tangIter, |string|, "tangent to iterate on: **current**, **initial** or **noTangent** (optional: default = current)"
   $tangIncr, |string|, "tangent to increment on: **current**, **initial** or **noTangent** (optional: default = current)"
   $maxDim, |integer|, "maximum number of iterations before the tangent is formed again and the acceleration restarts (optional: default = 3)"
   $numTerms, |integer|, "number of terms in the secant update (optional: default = 2)"
   $R1 $R2, |float|, "cut-out factors that suppress overly large secant updates; Crisfield recommends 3.5 and 0.3 (optional)"
   -factorOnce, |string|, "assemble and factor the increment tangent in the first step, and keep it for all later steps, until the domain changes, e.g. nodes or elements are added or removed (optional). Also accepted as ``-factorIncrementOnce``"


.. rubric:: Discussion

This command is used to construct a SecantNewton algorithm, which uses a two-term secant update to accelerate the convergence of the :ref:`ModifiedNewton` method [1]_.

.. note::

   Secant-Newton already uses one increment tangent for all the iterations of each step. ``-factorOnce`` keeps that same tangent for the later steps, instead of forming it again at each step. Using ``-increment initial`` with ``-iterate noTangent`` or ``-iterate initial`` turns on ``-factorOnce`` automatically. If ``-factorOnce`` is given without ``-iterate``, OpenSees warns and uses ``-iterate noTangent``. If ``-factorOnce`` conflicts with the ``-iterate`` tangent (e.g. ``-iterate current``), OpenSees warns and turns ``-factorOnce`` off.

.. admonition:: Example:

   The following example creates a SecantNewton algorithm with Crisfield's recommended cut-out factors.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            algorithm SecantNewton -cutOut 3.5 0.3

      .. tab:: Python

         .. code-block:: python

            ops.algorithm('SecantNewton', '-cutOut', 3.5, 0.3)

Code Developed by: |mhs|

.. [1] Crisfield, M.A., Non-linear Finite Element Analysis of Solids and Structures, Vol. 1, Wiley, 1991.
