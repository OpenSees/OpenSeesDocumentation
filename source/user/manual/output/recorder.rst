.. _recorder:

recorder Command
****************

This command is used to construct a Recorder object, which monitors the model during the analysis and writes results for the user. Recorders write after every converged step (or at a time interval given by the user), to the screen, files, databases or, through the TCP/IP options, to another process.

.. tabs::

   .. tab:: Tcl

      .. function:: recorder $recorderType $arg1 $arg2 ...

   .. tab:: Python

      .. code-block:: python

         ops.recorder(recorderType, *args)

The type of recorder created, and the additional arguments required, depend on **$recorderType**:

.. toctree::
   :caption: 1. Recorders to record Node Information
   :maxdepth: 1

   NodeRecorder
   EnvelopeNodeRecorder
   DriftRecorder

.. toctree::
   :caption: 2. Recorders to record Element Information
   :maxdepth: 1

   ElementRecorder
   EnvelopeElementRecorder

.. toctree::
   :caption: 3. Recorders for Graphic output
   :maxdepth: 1

   PlotRecorder
   VTK

.. toctree::
   :caption: 4. Recorders for whole-model output
   :maxdepth: 1

   PVDRecorder
   MPCORecorder
   GmshRecorder
   VTKHDFRecorder

.. note::

   #. OpenSees writes no results unless the user creates recorders (or uses the output commands) in the script.
   #. The command returns an integer tag, **> 0**, if the recorder was created, and **-1** if it failed (the reason is printed). Store the tag in a variable to remove the recorder later with the :ref:`remove` command.
   #. Output files may not be complete until the recorder is closed. Recorders are closed when they are removed, or by the **wipe** command or the end of the script.
   #. Not all recorders are available in both interpreters, and some are only available if OpenSees was built with an optional library. See the page of each recorder.

Code Developed by: |fmk|
