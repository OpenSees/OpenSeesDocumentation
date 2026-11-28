.. _pathTimeSeries:

Path TimeSeries
***************

This command is used to construct a TimeSeries object in which the relationship between time and load factor is given by the user as a series of points. The points can be given in the script or read from a file, and either at a constant time interval or at times given by the user. Between points the load factor is found by linear interpolation. It is the series used for recorded ground motions and for any other arbitrary load history.

There are five ways to specify the path:

.. tabs::

   .. tab:: Tcl

      1. Values in the script, at a constant time interval:

      .. function:: timeSeries Path $tag -dt $dt -values {list_of_values} <-factor $cFactor> <-useLast> <-prependZero> <-startTime $tStart>

      2. Values in a file, at a constant time interval:

      .. function:: timeSeries Path $tag -dt $dt -filePath $filePath <-factor $cFactor> <-useLast> <-prependZero> <-startTime $tStart>

      3. Times and values in the script:

      .. function:: timeSeries Path $tag -time {list_of_times} -values {list_of_values} <-factor $cFactor>

      4. Times and values in two files:

      .. function:: timeSeries Path $tag -fileTime $fileTime -filePath $filePath <-factor $cFactor>

      5. Times and values as pairs in one file:

      .. function:: timeSeries Path $tag -file $fileName <-factor $cFactor> <-useLast>

   .. tab:: Python

      .. code-block:: python

         # 1. values in the script, at a constant time interval
         ops.timeSeries('Path', tag, '-dt', dt, '-values', *values, '-factor', cFactor, '-useLast', '-prependZero', '-startTime', tStart)

         # 2. values in a file, at a constant time interval
         ops.timeSeries('Path', tag, '-dt', dt, '-filePath', filePath, '-factor', cFactor, '-useLast', '-prependZero', '-startTime', tStart)

         # 3. times and values in the script
         ops.timeSeries('Path', tag, '-time', *times, '-values', *values, '-factor', cFactor)

         # 4. times and values in two files
         ops.timeSeries('Path', tag, '-fileTime', fileTime, '-filePath', filePath, '-factor', cFactor)

         # 5. times and values as pairs in one file
         ops.timeSeries('Path', tag, '-file', fileName, '-factor', cFactor, '-useLast')

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $tag, |integer|, unique tag among TimeSeries objects
   $dt, |float|, time interval between the values
   {list_of_values}, |listFloat|, load factor values (in Python given as separate arguments)
   {list_of_times}, |listFloat|, times of the values (in Python given as separate arguments)
   $filePath, |string|, file containing the load factor values
   $fileTime, |string|, file containing the times of the values in **$filePath**
   $fileName, |string|, file containing time and value pairs
   $cFactor, |float|, factor applied to all values (optional: default = 1.0)
   -useLast, |string|, "after the last point use the last value instead of 0.0 (optional; forms 1, 2 and 5)"
   -prependZero, |string|, "add a 0.0 value before the first value (optional; forms 1 and 2)"
   $tStart, |float|, "time of the first value (optional; forms 1 and 2; default = 0.0)"

.. note::

   #. Values in a file are read as a sequence of numbers separated by spaces or line breaks; the layout of the lines does not matter. A file with a header, such as a PEER .AT2 record, must have its header removed first.
   #. Before the first point the load factor is 0.0. After the last point it is 0.0 unless **-useLast** is given. Watch for numerical round-off: an analysis whose last step lands just past the last point gets 0.0.
   #. The transient integrators in OpenSees assume the structure starts at rest. A series used for a ground motion or a dynamic load should therefore start at 0.0. **-prependZero** guarantees this by adding a zero value at the start of the series.
   #. **-useLast**, **-prependZero** and **-startTime** are accepted only by the forms listed in the table. They are ignored by the other forms.

.. admonition:: Example:

   The following example creates two path time series. Tag **1** is a ground acceleration record in the file ``elCentro.dat``, with values at **0.02** sec, scaled by **g** to convert from g to in/sec². Tag **2** is given by four points at uneven times.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            set g 386.1
            timeSeries Path 1 -dt 0.02 -filePath elCentro.dat -factor $g
            timeSeries Path 2 -time {0.0 0.2 0.4 1.0} -values {0.0 1.0 2.0 0.0}

      .. tab:: Python

         .. code-block:: python

            g = 386.1
            ops.timeSeries('Path', 1, '-dt', 0.02, '-filePath', 'elCentro.dat', '-factor', g)
            ops.timeSeries('Path', 2, '-time', 0.0, 0.2, 0.4, 1.0, '-values', 0.0, 1.0, 2.0, 0.0)

Code Developed by: |fmk|
