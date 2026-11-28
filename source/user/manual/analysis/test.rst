.. _test:

test Command
************

.. tabs::

   .. tab:: Tcl

      .. function:: test $testType $arg1 ...

   .. tab:: Python

      .. code-block:: python

         ops.test(testType, *args)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $testType, |string|, the type of convergence test
   $arg1 ..., |list|, arguments that depend on the type

The following subsections contain information about each type of convergence test and its arguments:

.. toctree::
   :maxdepth: 1

   test/NormUnbalance
   test/NormDispIncr
   test/NormEnergyIncr
   test/RelativeNormUnbalance
   test/RelativeNormDispIncr
   test/RelativeEnergyIncr
   test/TotalRelativeNormDisplacementIncrement
   test/NormDispAndUnbalance
   test/FixedNumberIterations


.. rubric:: Discussion

This command is used to construct the ConvergenceTest object, which the solution :ref:`algorithm` uses to decide whether convergence has been reached at each iteration of a step. The test is applied to the matrix equation :math:`\mathbf{A} \mathbf{x} = \mathbf{b}` stored in the :ref:`system`. For the usual integrators and algorithms, :math:`\mathbf{x}` is the displacement increment and :math:`\mathbf{b}` the unbalanced force.

.. csv-table::
   :header: "Test", "Quantity checked"
   :widths: 30, 50

   :ref:`NormUnbalance`, ":math:`\left\| \mathbf{b} \right\| \le tol`"
   :ref:`NormDispIncr`, ":math:`\left\| \mathbf{x} \right\| \le tol`"
   :ref:`EnergyIncr`, ":math:`\frac{1}{2} \mathbf{x}^T \mathbf{b} \le tol`"
   :ref:`RelativeNormUnbalance`, "norm of :math:`\mathbf{b}` relative to its value at the first iteration"
   :ref:`RelativeNormDispIncr`, "norm of :math:`\mathbf{x}` relative to its value at the first iteration"
   :ref:`RelativeEnergyIncr`, "energy increment relative to its value at the first iteration"
   :ref:`RelativeTotalNormDispIncr <TotalRelativeNormDisplacementIncrement>`, "norm of :math:`\mathbf{x}` relative to the sum of the norms in the step"
   :ref:`NormDispAndUnbalance`, "norms of both :math:`\mathbf{x}` and :math:`\mathbf{b}` (or either, for NormDispOrUnbalance)"
   :ref:`FixedNumberIterations`, "none: a fixed number of iterations is performed"

.. note::

   #. The tolerance of the absolute tests (NormUnbalance, NormDispIncr, EnergyIncr) depends on the units and size of the model. The relative tests do not, but need at least two iterations to converge.
   #. If no test has been created when the :ref:`analysis` command is given, a **NormUnbalance** test with a tolerance of 1.0e-6 and 25 iterations is used.
   #. The :ref:`LinearAlgorithm` and :ref:`ExpressNewton` algorithms do not check convergence.

Code Developed by: |fmk|
