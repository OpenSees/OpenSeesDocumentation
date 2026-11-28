.. _envelopeNodeRecorder:

EnvelopeNode Recorder
*********************

This command is used to construct an EnvelopeNode recorder, which records the minimum, maximum and maximum absolute value of the response of a number of nodes over the whole analysis.

.. tabs::

   .. tab:: Tcl

      .. function:: recorder EnvelopeNode <-file $fileName> <-xml $fileName> <-binary $fileName> <-fileCSV $fileName> <-tcp $inetAddress $port> <-precision $nSD> <-time> <-dT $deltaT> <-closeOnWrite> <-timeSeries $tsTag1 $tsTag2 ...> <-node $node1 $node2 ...> <-nodeRange $startNode $endNode> <-region $regionTag> -dof $dof1 $dof2 ... $respType
         :noindex:

   .. tab:: Python

      .. code-block:: python

         ops.recorder('EnvelopeNode', '-file', fileName, '-xml', fileName, '-binary', fileName, '-csv', fileName, '-tcp', inetAddress, port, '-precision', nSD, '-time', '-dT', deltaT, '-closeOnWrite', '-timeSeries', *tsTags, '-node', *nodeTags, '-nodeRange', startNode, endNode, '-region', regionTag, '-dof', *dofs, respType)

The arguments are the same as for the :ref:`nodeRecorder`, and the same response types can be recorded.

.. note::

   #. The output contains three lines: the **minimum**, the **maximum** and the **maximum absolute** value of each recorded response. With **-time**, each value is preceded by the time at which it occurred.
   #. The envelope is written when the recorder is closed, e.g. by the **wipe** command, the :ref:`remove` command, or the end of the script. The file is empty until then.
   #. As for the :ref:`nodeRecorder`, **-timeSeries** adds the value of a time series to the response, e.g. to record the envelope of the **absolute** accelerations in an analysis with a :ref:`uniformExcitation` pattern.
   #. **-dT** sets how often the envelope is updated. It is rarely needed for this recorder.

.. admonition:: Example:

   The following example creates two EnvelopeNode recorders:

   #. The first records in the file ``nodesD.out`` the envelope of the **x** and **y** (**1** and **2**) displacements of nodes **1**, **2**, **3** and **4**, with the time at which each value occurred.
   #. The second records in the file ``nodesA.out`` the envelope of the total accelerations of the same nodes, i.e. their relative accelerations plus the ground accelerations given by time series **1** (x direction) and **2** (y direction).

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            recorder EnvelopeNode -file nodesD.out -time -node 1 2 3 4 -dof 1 2 disp
            recorder EnvelopeNode -file nodesA.out -timeSeries 1 2 -time -node 1 2 3 4 -dof 1 2 accel

      .. tab:: Python

         .. code-block:: python

            ops.recorder('EnvelopeNode', '-file', 'nodesD.out', '-time', '-node', 1, 2, 3, 4, '-dof', 1, 2, 'disp')
            ops.recorder('EnvelopeNode', '-file', 'nodesA.out', '-timeSeries', 1, 2, '-time', '-node', 1, 2, 3, 4, '-dof', 1, 2, 'accel')

Code Developed by: |fmk|
