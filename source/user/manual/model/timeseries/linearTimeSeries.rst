.. _linearTimeSeries:

Linear TimeSeries
*****************

This command is used to construct a TimeSeries object in which the load factor is linearly proportional to the time in the domain:

.. math::

   \lambda(t) = cFactor \cdot t

.. figure:: figures/LinearTimeSeries.gif
   :align: center
   :figclass: align-center

   Linear Time Series

.. tabs::

   .. tab:: Tcl

      .. function:: timeSeries Linear $tag <-factor $cFactor>

   .. tab:: Python

      .. code-block:: python

         ops.timeSeries('Linear', tag, '-factor', cFactor)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $tag, |integer|, unique tag among TimeSeries objects
   $cFactor, |float|, the slope of the load factor with time (optional: default = 1.0)

.. note::

   A Linear series is typically used in static analysis with the **LoadControl** integrator. The integrator increments the (pseudo) time by a fixed amount each step, so with the default factor of 1.0 the load factor equals the time, e.g. 10 steps of 0.1 apply the full load.

.. admonition:: Example:

   The following example creates two linear time series: tag **1** with a factor of **1.0**, and tag **2** with a factor of **20.0**, i.e. a load factor of **20.0** at time **1.0**.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            timeSeries Linear 1
            timeSeries Linear 2 -factor 20.0

      .. tab:: Python

         .. code-block:: python

            ops.timeSeries('Linear', 1)
            ops.timeSeries('Linear', 2, '-factor', 20.0)

Code Developed by: |fmk|
