Output Commands
---------------

These are the commands added to the interpreter to output results. Unlike many other finite element programs, OpenSees writes no results unless the script asks for them. There are two ways to do so:

* **Recorders** write chosen responses of the model, e.g. nodal displacements or element forces, after every converged step of the analysis (or at intervals), to the screen, files or databases.
* **Output commands** return a response, e.g. the displacement of a node, when the command is called. The value can be printed, or used in the script, e.g. to decide what to do next.

.. toctree::
   :maxdepth: 1

   output/recorder
   output/printModel
   output/printA
