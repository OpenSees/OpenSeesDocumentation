.. _pvdRecorder:

PVD Recorder
************

This command is used to construct a PVD recorder, a *whole model* recorder that writes the mesh of the model and selected nodal and element responses in the VTK XML format, for visualization in `ParaView <https://www.paraview.org/>`_. It writes a ParaView collection file, ``$baseName.pvd``, and for each recorded step one or more ``.vtu`` files in the folder ``$baseName``.

.. tabs::

   .. tab:: Tcl

      .. function:: recorder PVD $baseName <-precision $nSD> <-dT $deltaT> $respType1 $respType2 ... <eigen $numModes> <eleResponse $eleResp>
         :noindex:

   .. tab:: Python

      .. code-block:: python

         ops.recorder('PVD', baseName, '-precision', nSD, '-dT', deltaT, *respTypes, 'eigen', numModes, 'eleResponse', eleResp)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $baseName, |string|, "base name of the collection file (``$baseName.pvd``) and of the folder that holds the ``.vtu`` files"
   $nSD, |integer|, number of significant digits written (optional: default = 10)
   $deltaT, |float|, "record only when at least this much time has passed since the last record (optional: default = record every step)"
   $respType, |string|, "nodal response to record: **disp**, **vel**, **accel**, **incrDisp**, **reaction**, **pressure**, **unbalancedLoad** or **mass**"
   $numModes, |integer|, record the first **numModes** mode shapes (after an **eigen** command)
   $eleResp, |string|, "element response to record, e.g. **stress** (see note 3)"

.. warning::

   The folder **$baseName** must exist before the recorder writes, as the recorder does not create it. If it does not exist, a warning ``Failed to open file ./$baseName/...vtu`` is printed at every step and no results are saved. Create it in the script, as shown in the example.

.. note::

   #. Open ``$baseName.pvd`` in ParaView to see the results, and to animate them over time.
   #. The ``.vtu`` files are named ``$baseName_T$time_P$part.vtu``, where **$time** is the time of the step and **$part** numbers groups of elements in the model.
   #. **eleResponse** is followed by a single response, which is passed to the elements in the same way as for the :ref:`elementRecorder`. It must be supported by the elements of the model.
   #. The type can also be given as **pvd**.

.. admonition:: Example:

   The following example creates the folder ``results`` and a PVD recorder that writes the displacements, reactions and element stresses to ``results.pvd`` and the folder ``results``.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            file mkdir results
            recorder PVD results disp reaction eleResponse stress

      .. tab:: Python

         .. code-block:: python

            import os
            os.makedirs('results', exist_ok=True)
            ops.recorder('PVD', 'results', 'disp', 'reaction', 'eleResponse', 'stress')

Code Developed by: |zhuminjie|
