.. _rectangularTimeSeries:

Rectangular TimeSeries
**********************

This command is used to construct a TimeSeries object in which the load factor is constant between a start and an end time, and 0.0 otherwise:

.. math::

   \lambda(t) = \begin{cases}
   cFactor, & tStart \le t \le tEnd \\
   0.0, & \text{otherwise}
   \end{cases}

.. figure:: figures/RectangularTimeSeries.gif
   :align: center
   :figclass: align-center

   Rectangular Time Series

.. tabs::

   .. tab:: Tcl

      .. function:: timeSeries Rectangular $tag $tStart $tEnd <-factor $cFactor>

   .. tab:: Python

      .. code-block:: python

         ops.timeSeries('Rectangular', tag, tStart, tEnd, '-factor', cFactor)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $tag, |integer|, unique tag among TimeSeries objects
   $tStart, |float|, start time of the non-zero load factor
   $tEnd, |float|, end time of the non-zero load factor
   $cFactor, |float|, the load factor between tStart and tEnd (optional: default = 1.0)

.. note::

   A Rectangular series applies its load suddenly at tStart and removes it suddenly at tEnd. In a transient analysis this is a step (or block) load, which excites the structure dynamically.

.. admonition:: Example:

   The following example creates a rectangular time series with tag **1**, a start time of **0.0**, an end time of **10.0** and a load factor of **2.0**.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            timeSeries Rectangular 1 0.0 10.0 -factor 2.0

      .. tab:: Python

         .. code-block:: python

            ops.timeSeries('Rectangular', 1, 0.0, 10.0, '-factor', 2.0)

Code Developed by: |fmk|
