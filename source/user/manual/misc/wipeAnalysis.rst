.. _wipeAnalysis:

wipeAnalysis Command
********************

This command is used to remove all the analysis objects, e.g. the integrator, algorithm and system of equations, while keeping the model and its current state. It is needed, for example, to switch from a static analysis to a transient analysis, e.g. from a gravity analysis to the analysis of the following earthquake response.

.. tabs::

   .. tab:: Tcl

      .. describe:: wipeAnalysis

   .. tab:: Python

      .. code-block:: python

         ops.wipeAnalysis()

.. warning::

   #. The time in the domain is not reset, as it is by :ref:`wipe`.
   #. The loads are not changed. They remain active, and vary with their time series in the following analysis, unless :ref:`loadConst` is used.
   #. In Tcl there is **no** space between **wipe** and **Analysis**. ``wipe Analysis``, with a space, is the :ref:`wipe` command, which removes the whole model.

.. admonition:: Example:

   The following example, after a gravity analysis, holds the gravity loads constant, resets the time, and removes the analysis objects so that a transient analysis can be defined.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            loadConst -time 0.0
            wipeAnalysis

      .. tab:: Python

         .. code-block:: python

            ops.loadConst('-time', 0.0)
            ops.wipeAnalysis()

Code Developed by: |fmk|
