.. _envelopeElementRecorder:

EnvelopeElement Recorder
************************

This command is used to construct an EnvelopeElement recorder, which records the minimum, maximum and maximum absolute value of the response of a number of elements over the whole analysis.

.. tabs::

   .. tab:: Tcl

      .. function:: recorder EnvelopeElement <-file $fileName> <-xml $fileName> <-binary $fileName> <-fileCSV $fileName> <-tcp $inetAddress $port> <-precision $nSD> <-time> <-dT $deltaT> <-closeOnWrite> <-ele $ele1 $ele2 ...> <-eleRange $startEle $endEle> <-region $regionTag> $arg1 $arg2 ...
         :noindex:

   .. tab:: Python

      .. code-block:: python

         ops.recorder('EnvelopeElement', '-file', fileName, '-xml', fileName, '-binary', fileName, '-csv', fileName, '-tcp', inetAddress, port, '-precision', nSD, '-time', '-dT', deltaT, '-closeOnWrite', '-ele', *eleTags, '-eleRange', startEle, endEle, '-region', regionTag, *args)

The arguments are the same as for the :ref:`elementRecorder`, and the same responses can be recorded, including section and fiber responses.

.. note::

   #. The output contains three lines: the **minimum**, the **maximum** and the **maximum absolute** value of each recorded response. With **-time**, each value is preceded by the time at which it occurred.
   #. The envelope is written when the recorder is closed, e.g. by the **wipe** command, the :ref:`remove` command, or the end of the script. The file is empty until then.

.. admonition:: Example:

   The following example records the envelope of the global end forces of element **1**, and of the forces in its first section, with the time at which each value occurred.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            recorder EnvelopeElement -file ele1global.out -time -ele 1 globalForce
            recorder EnvelopeElement -file ele1sec1.out -time -ele 1 section 1 force

      .. tab:: Python

         .. code-block:: python

            ops.recorder('EnvelopeElement', '-file', 'ele1global.out', '-time', '-ele', 1, 'globalForce')
            ops.recorder('EnvelopeElement', '-file', 'ele1sec1.out', '-time', '-ele', 1, 'section', 1, 'force')

Code Developed by: |fmk|
