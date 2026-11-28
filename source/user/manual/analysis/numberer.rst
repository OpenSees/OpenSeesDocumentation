.. _numberer:

numberer Command
****************

.. tabs::

   .. tab:: Tcl

      .. function:: numberer $numbererType

   .. tab:: Python

      .. code-block:: python

         ops.numberer(numbererType)

.. csv-table:: 
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $numbererType, |string|, "the type of numberer: **Plain**, **RCM** or **AMD**"

The following subsections contain information about each type of numberer:

.. toctree::
   :maxdepth: 1

   numberer/PlainNumberer
   numberer/RCM
   numberer/AMD


.. rubric:: Discussion

This command is used to construct the DOF_Numberer object, which determines the mapping between the degrees-of-freedom at the nodes and the equation numbers in the system of equations, i.e. the order in which the equations are numbered.

The numbering does not change the results, but it can have a large effect on the memory needed to store the system of equations and the time to solve it:

* For the banded and profile systems, e.g. **BandGeneral**, **BandSPD** and **ProfileSPD**, the memory and time depend on the bandwidth or profile of the matrix. Use :ref:`numbererRCM`, which reduces them.
* The sparse systems **Umfpack**, **SuperLU** and **SparseSYM** reorder the equations themselves, so the numbering makes little difference and :ref:`numbererPlain` is fine.

.. note::

   #. If no numberer has been created when the :ref:`analysis` command is given, an **RCM** numberer is used.
   #. In the parallel versions of OpenSees, **Plain** and **RCM** create the parallel versions of these numberers.

Code Developed by: |fmk|
