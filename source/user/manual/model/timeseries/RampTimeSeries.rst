.. _RampSeries:

Ramp TimeSeries
***************

This command is used to construct a TimeSeries object in which the load factor ramps from 0.0 to 1.0 over a specified time, and then stays at 1.0. The ramp can be scaled, offset, and smoothed at its start and end so that the load factor has a continuous derivative. The load factor is:

.. math::

   \lambda(t) = offset + cFactor \cdot \begin{cases}
   0.0 & t \le t_{Start} \\
   \left( \dfrac{t - t_{Start}}{t_{Ramp}} \right)^2 \dfrac{2}{S(2-S)} & t \le t_{Start} + S \dfrac{t_{Ramp}}{2} \\
   \dfrac{1}{2} + \left( \dfrac{t - t_{Start} - \frac{t_{Ramp}}{2}}{t_{Ramp}} \right) \dfrac{2}{2-S} & t \le t_{Start} + t_{Ramp} - S \dfrac{t_{Ramp}}{2} \\
   1 - \left( \dfrac{t - t_{Start} - t_{Ramp}}{t_{Ramp}} \right)^2 \dfrac{2}{S(2-S)} & t \le t_{Start} + t_{Ramp} \\
   1.0 & \text{otherwise}
   \end{cases}

where :math:`S` is the smoothness, :math:`0 \le S \le 1`. With :math:`S = 0` (the default) the ramp is linear. With :math:`S > 0` the start and end of the ramp are replaced by parabolas, each lasting :math:`S \, t_{Ramp}/2`.

.. figure:: figures/RampTimeSeries.png
   :align: center
   :figclass: align-center

   Ramp Time Series

.. tabs::

   .. tab:: Tcl

      .. function:: timeSeries Ramp $tag $tStart $tRamp <-smooth $smoothness> <-offset $offset> <-factor $cFactor>

   .. tab:: Python

      .. code-block:: python

         ops.timeSeries('Ramp', tag, tStart, tRamp, '-smooth', smoothness, '-offset', offset, '-factor', cFactor)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $tag, |integer|, unique tag among TimeSeries objects
   $tStart, |float|, time at which the ramp starts
   $tRamp, |float|, duration of the ramp (must be > 0)
   $smoothness, |float|, smoothness of the start and end of the ramp (optional: 0 ≤ smoothness ≤ 1; default = 0.0)
   $offset, |float|, constant added to the load factor at all times (optional: default = 0.0)
   $cFactor, |float|, scale factor applied to the ramp (optional: default = 1.0)

.. note::

   The offset is applied at all times, including before tStart, so with a non-zero offset the load factor is not zero at the start of the analysis.

.. admonition:: Example 1:

   .. figure:: figures/RampTimeSeries_2.png
      :align: right
      :figclass: align-right

   The following example creates a ramp time series with tag **1**, a start time of **5.0**, a ramp time of **30.0**, a smoothness of **0.25**, an offset of **-1.0** and a scale factor of **2.0**.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            timeSeries Ramp 1 5.0 30.0 -smooth 0.25 -offset -1.0 -factor 2.0

      .. tab:: Python

         .. code-block:: python

            ops.timeSeries('Ramp', 1, 5.0, 30.0, '-smooth', 0.25, '-offset', -1.0, '-factor', 2.0)

.. admonition:: Example 2:

   .. figure:: figures/RampTimeSeries_3.png
      :align: right
      :figclass: align-right

   The following example creates a ramp time series with tag **2**, a start time of **10.0**, a ramp time of **30.0**, a smoothness of **0.1**, an offset of **2.0** and a scale factor of **-2.0**.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            timeSeries Ramp 2 10.0 30.0 -smooth 0.1 -offset 2.0 -factor -2.0

      .. tab:: Python

         .. code-block:: python

            ops.timeSeries('Ramp', 2, 10.0, 30.0, '-smooth', 0.1, '-offset', 2.0, '-factor', -2.0)

Code Developed by: `Codi McKee <mailto:cmckee@tamu.edu>`_ (Texas A&M University)
