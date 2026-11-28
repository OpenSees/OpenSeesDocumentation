.. _triangleTimeSeries:

Triangle TimeSeries
*******************

This command is used to construct a TimeSeries object in which the load factor is a periodic triangular wave of the time in the domain, between a start and an end time. Each period the load factor rises linearly from 0 to **cFactor**, falls to **-cFactor**, and returns to 0. Outside the interval tStart to tEnd the load factor is 0.0.

.. figure:: figures/TriangularTimeSeries.png
   :align: center
   :figclass: align-center

   Triangle Time Series

.. tabs::

   .. tab:: Tcl

      .. function:: timeSeries Triangle $tag $tStart $tEnd $period <-factor $cFactor> <-shift $shift> <-zeroShift $zeroShift>

   .. tab:: Python

      .. code-block:: python

         ops.timeSeries('Triangle', tag, tStart, tEnd, period, '-factor', cFactor, '-shift', shift, '-zeroShift', zeroShift)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $tag, |integer|, unique tag among TimeSeries objects
   $tStart, |float|, start time of the non-zero load factor
   $tEnd, |float|, end time of the non-zero load factor
   $period, |float|, period of the triangular wave
   $cFactor, |float|, amplitude of the triangular wave (optional: default = 1.0)
   $shift, |float|, phase shift **in time units** (optional: default = 0.0)
   $zeroShift, |float|, constant added to the load factor between tStart and tEnd (optional: default = 0.0)

.. note::

   A triangular wave is a convenient way to apply a cyclic displacement history, e.g. with a :ref:`sp <Spload>` command in a Plain pattern, in which each cycle loads, unloads, reverses and returns to zero at a constant rate.

.. admonition:: Example:

   The following example creates a triangular time series with tag **1**, a start time of **0.0**, an end time of **10.0**, a period of **1.0** and an amplitude of **2.0**.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            timeSeries Triangle 1 0.0 10.0 1.0 -factor 2.0

      .. tab:: Python

         .. code-block:: python

            ops.timeSeries('Triangle', 1, 0.0, 10.0, 1.0, '-factor', 2.0)

Code Developed by: |andreas|
