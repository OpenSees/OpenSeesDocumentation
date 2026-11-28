.. _pulseTimeSeries:

Pulse TimeSeries
****************

This command is used to construct a TimeSeries object in which the load factor is a periodic train of rectangular pulses, between a start and an end time. In each period the load factor is **cFactor** from the start of the period up to, but not including, the fraction **width** of the period, and 0.0 for the rest. Outside the interval tStart to tEnd the load factor is 0.0.

.. figure:: figures/PulseTimeSeries.png
   :align: center
   :figclass: align-center

   Pulse Time Series

.. tabs::

   .. tab:: Tcl

      .. function:: timeSeries Pulse $tag $tStart $tEnd $period <-width $width> <-factor $cFactor> <-shift $shift> <-zeroShift $zeroShift>

   .. tab:: Python

      .. code-block:: python

         ops.timeSeries('Pulse', tag, tStart, tEnd, period, '-width', width, '-factor', cFactor, '-shift', shift, '-zeroShift', zeroShift)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $tag, |integer|, unique tag among TimeSeries objects
   $tStart, |float|, start time of the non-zero load factor
   $tEnd, |float|, end time of the non-zero load factor
   $period, |float|, period of the pulse train
   $width, |float|, pulse width as a fraction of the period (optional: default = 0.5)
   $cFactor, |float|, height of the pulses (optional: default = 1.0)
   $shift, |float|, phase shift **in time units** (optional: default = 0.0)
   $zeroShift, |float|, constant added to the load factor between tStart and tEnd (optional: default = 0.0)

.. note::

   #. Within each period the pulse is on for :math:`0 \le k < width` and off for :math:`width \le k < 1`, where :math:`k` is the fraction of the period that has passed. The pulse is therefore **off** at the instant :math:`k = width`. Similarly, the series is non-zero for :math:`tStart \le t \le tEnd`, so it is still **on** at :math:`t = tEnd` if a pulse starts there.

   #. **Round-off.** Computers store numbers in binary, and most decimal numbers, such as 0.1 or 0.8, cannot be stored exactly; they are stored as the nearest binary number. The time in an analysis is found by adding the time step again and again, and the fraction :math:`k` is found by dividing by the period, so both carry small round-off errors. When an analysis step lands exactly on a switching time, the comparison :math:`k < width` can then go either way. For example, with a period of 1.0:

      * with ``-width 0.25`` and steps of 0.05 the pulse is off at t = 0.25, as expected, but
      * with ``-width 0.8`` and steps of 0.1 the pulse is still **on** at t = 0.8, because of round-off in the computed time and fraction.

      To make the result predictable, nudge the number slightly away from the switching time: ``-width 0.8000000001`` to make sure the pulse is still on at t = 0.8, or ``-width 0.7999999999`` to make sure it is off. Example 2 below shows this for a width of 0.25. The same applies to tStart and tEnd, of this and the other time series, whenever an analysis step can land exactly on them.

.. admonition:: Example 1:

   The following example creates a pulse time series with tag **1**, a start time of **0.0**, an end time of **10.0**, a period of **1.0**, a pulse width of **0.25** of the period and a pulse height of **2.0**.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            timeSeries Pulse 1 0.0 10.0 1.0 -width 0.25 -factor 2.0

      .. tab:: Python

         .. code-block:: python

            ops.timeSeries('Pulse', 1, 0.0, 10.0, 1.0, '-width', 0.25, '-factor', 2.0)

   The load factor :math:`\lambda` it gives at some times :math:`t` is shown below. In each period the pulse is on from the start of the period up to, but not including, a quarter of the way through, so :math:`\lambda` = 2.0 for 0.0 :math:`\le` t < 0.25, 1.0 :math:`\le` t < 1.25, and so on, and :math:`\lambda` = 0.0 at t = 0.25 itself. After 10.0 the load factor is 0.0.

   .. list-table::
      :header-rows: 1
      :stub-columns: 1

      * - t
        - 0.0
        - 0.125
        - 0.25
        - 0.5
        - 0.875
        - 1.0
        - 1.125
        - 1.25
        - ...
        - 9.875
        - 10.0
        - 10.125
      * - :math:`\lambda`
        - 2.0
        - 2.0
        - 0.0
        - 0.0
        - 0.0
        - 2.0
        - 2.0
        - 0.0
        - ...
        - 0.0
        - 2.0
        - 0.0

   Note that :math:`\lambda` is 2.0 at exactly t = tEnd = 10.0: tEnd is included in the interval, and a new pulse starts there because tEnd - tStart is a whole number of periods.

.. admonition:: Example 2:

   The following example is Example 1 with the pulse width nudged from 0.25 to **0.2500000001**, so that the pulse is still on at the end of each quarter period, i.e. at t = 0.25, 1.25, 2.25, and so on (see the note on round-off above).

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            timeSeries Pulse 2 0.0 10.0 1.0 -width 0.2500000001 -factor 2.0

      .. tab:: Python

         .. code-block:: python

            ops.timeSeries('Pulse', 2, 0.0, 10.0, 1.0, '-width', 0.2500000001, '-factor', 2.0)

   Compared with Example 1, :math:`\lambda` is now 2.0 at t = 0.25 and t = 1.25:

   .. list-table::
      :header-rows: 1
      :stub-columns: 1

      * - t
        - 0.0
        - 0.125
        - 0.25
        - 0.375
        - 0.875
        - 1.0
        - 1.125
        - 1.25
        - 1.375
        - ...
        - 10.0
        - 10.125
      * - :math:`\lambda`
        - 2.0
        - 2.0
        - 2.0
        - 0.0
        - 0.0
        - 2.0
        - 2.0
        - 2.0
        - 0.0
        - ...
        - 2.0
        - 0.0

Code Developed by: |andreas|
