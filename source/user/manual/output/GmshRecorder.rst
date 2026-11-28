.. _gmshRecorder:

GMSH Recorder
*************

This command is used to construct a GMSH recorder, a *whole model* recorder that writes the geometry of the model, along with selected responses, in the ``.msh`` file format (legacy version 2), for visualization with the `gmsh <https://gmsh.info/>`_ program. The recorder can be used in parallel models (both OpenSeesMP and OpenSeesSP).

.. tabs::

   .. tab:: Tcl

      .. function:: recorder gmsh $fileBaseName $respType1 $respType2 ... <eigen $numModes> <-precision $nSD> <eleResponse $arg1 $arg2 ...>
         :noindex:

   .. tab:: Python

      .. code-block:: python

         ops.recorder('gmsh', fileBaseName, *respTypes, 'eigen', numModes, '-precision', nSD, 'eleResponse', *args)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $fileBaseName, |string|, base name of the files to which output is sent (see note 1)
   $respType, |string|, "nodal response to record: **disp**, **vel**, **accel**, **incrDisp**, **reaction**, **pressure**, **unbalancedLoad** or **mass**"
   $numModes, |integer|, record the first **numModes** mode shapes (after an **eigen** command)
   $nSD, |integer|, number of significant digits written (optional)
   $arg1 $arg2 ..., |list|, "element response to record, passed to the elements in the same way as for the :ref:`elementRecorder`"

.. note::

   #. The recorder writes several files, named ``$fileBaseName.$respType.$rank.msh``, where **$rank** is the MPI rank of the processor (always 0 in a sequential analysis). The mesh is written once, the first time the recorder writes, to the file ``$fileBaseName.mesh.$rank.msh``.
   #. **eleResponse** takes all the arguments that follow it, so it must be the last option.
   #. The type can also be given as **GMSH** in Tcl.

.. admonition:: Example:

   The following example records the displacements of the model.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            recorder gmsh results disp

      .. tab:: Python

         .. code-block:: python

            ops.recorder('gmsh', 'results', 'disp')

   The analysis writes the files ``results.mesh.0.msh``, which holds the mesh, and ``results.disp.0.msh``, which holds the nodal displacements. In gmsh, first open the ``mesh`` file, then merge the ``disp`` file into it to create a post-processing view.

Code Developed by: |jaabell| based on code by |mhscott|, |zhuminjie| and |fmk|.
