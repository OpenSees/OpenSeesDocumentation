.. _constantTimeSeries:

Constant TimeSeries
*******************

This command is used to construct a TimeSeries object in which the load factor is constant, independent of the time in the domain:

.. math::

   \lambda(t) = cFactor

.. figure:: figures/ConstantTimeSeries.gif
   :align: center
   :figclass: align-center

   Constant Time Series

.. tabs::

   .. tab:: Tcl

      .. function:: timeSeries Constant $tag <-factor $cFactor>

   .. tab:: Python

      .. code-block:: python

         ops.timeSeries('Constant', tag, '-factor', cFactor)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $tag, |integer|, unique tag among TimeSeries objects
   $cFactor, |float|, the load factor (optional: default = 1.0)

.. note::

   A Constant series is typically used for loads that are applied once and then held, such as gravity loads that remain on the structure during a subsequent lateral or dynamic analysis.

.. admonition:: Example:

   The following example creates two constant time series: tag **1** with a load factor of **1.0**, and tag **2** with a load factor of **10.0**.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            timeSeries Constant 1
            timeSeries Constant 2 -factor 10.0

      .. tab:: Python

         .. code-block:: python

            ops.timeSeries('Constant', 1)
            ops.timeSeries('Constant', 2, '-factor', 10.0)

Code Developed by: |fmk|
