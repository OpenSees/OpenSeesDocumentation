.. _PySimple1Gen:

PySimple1Gen Command
********************

.. tabs::

   .. tab:: Tcl

      .. function:: PySimple1Gen $file1 $file2 $file3 $file4 $file5 <$file6>

   .. tab:: Python

      Not available in the Python interpreter.

This command is used to construct PySimple1 materials [1]_ for pre-defined zeroLength elements, by writing them to files. It is available in Tcl only.

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $file1, |string|, "input file with the soil and pile properties required to define the PySimple1 materials"
   $file2, |string|, input file with the nodes of the mesh
   $file3, |string|, "input file with the zeroLength elements to which PySimple1 materials are assigned (p-y elements)"
   $file4, |string|, input file with the beam-column elements attached to the p-y elements
   $file5, |string|, output file to which the PySimple1 materials are written
   $file6, |string|, "output file to which the applied load patterns are written (optional)"


.. rubric:: Discussion

The files are structured so that they can be sourced by OpenSees from a master Tcl script: **$file2**, **$file3** and **$file4** both provide the information needed to create the PySimple1 materials, and define the nodes, the p-y zeroLength elements and the pile elements when sourced; **$file5** and **$file6**, once written, define the PySimple1 materials and the applied patterns when sourced.

.. note::

   #. Not available in the Python interpreter.
   #. See :ref:`PySimple1 <PySimple1>` for the material.

.. [1] Boulanger, R.W., Curras, C.J., Kutter, B.L., Wilson, D.W. and Abghari, A. "Seismic Soil-Pile-Structure Interaction Experiments and Analyses", Journal of Geotechnical and Geoenvironmental Engineering, ASCE, 125(9), 750-759, 1999.

Code Developed by: Scott J. Brandenberg
