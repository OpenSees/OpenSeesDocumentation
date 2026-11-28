.. _vtkRecorder:

VTK Recorder
************

This command is used to construct a VTK recorder, a *whole model* recorder that writes the mesh of the model and selected nodal and element responses in the VTK XML format, for visualization in `ParaView <https://www.paraview.org/>`_. It writes a ParaView collection file, ``$baseName.pvd``, and one ``.vtu`` file for each recorded step in the folder ``$baseName``, which it creates.

.. tabs::

   .. tab:: Tcl

      .. function:: recorder vtk $baseName $respType1 $respType2 ... <eigen $mode> <-precision $nSD> <-dT $deltaT> <eleResponse $arg1 $arg2 ...>
         :noindex:

   .. tab:: Python

      Not available in the Python interpreter.

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $baseName, |string|, "base name of the collection file (``$baseName.pvd``) and of the folder that holds the ``.vtu`` files"
   $respType, |string|, "nodal response to record: **disp**, **vel**, **accel**, **reaction**, **mass** or **unbalancedLoad**; **disp2**, **vel2**, **accel2**, **reaction2** and **disp3**, **vel3**, ... record only the first 2 or 3 components"
   $mode, |integer|, record the shape of this mode (after an **eigen** command)
   $nSD, |integer|, number of significant digits written (optional: default = 10)
   $deltaT, |float|, "record only when at least this much time has passed since the last record (optional: default = record every step)"
   $arg1 $arg2 ..., |list|, "element response to record, passed to the elements in the same way as for the :ref:`elementRecorder`, e.g. **localForce**"

.. note::

   #. This command is only available in the Tcl interpreter. In Python, use the :ref:`pvdRecorder`, which writes the same kind of files.
   #. **eleResponse** takes all the arguments that follow it, so it must be the last option.
   #. Only one **eigen** option is used. To record several mode shapes, use the :ref:`pvdRecorder`.
   #. Open ``$baseName.pvd`` in ParaView to see the results, and to animate them over time.
   #. The type can also be given as **VTK**.

.. admonition:: Example:

   The following example writes the displacements and accelerations at intervals of **0.1** to ``results.pvd`` and the folder ``results``.

   .. code-block:: tcl

      recorder vtk results disp accel -dT 0.1

Code Developed by: |fmk|
