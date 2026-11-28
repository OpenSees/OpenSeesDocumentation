.. _loadConst:

loadConst Command
*****************

This command is used to hold the loads in all existing load patterns constant at their current values, and optionally to set the time in the domain. It is typically used after a gravity analysis, so that the gravity loads stay on the structure during a following lateral or earthquake analysis.

.. tabs::

   .. tab:: Tcl

      .. function:: loadConst <-time $pseudoTime>

   .. tab:: Python

      .. code-block:: python

         ops.loadConst('-time', pseudoTime)

.. csv-table:: 
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $pseudoTime, |float|, time to which the domain is set (optional: default = the time is not changed)

.. note::

   #. The loads of each load pattern are held at the values they have when the command is called, i.e. the load factor of each pattern no longer changes with time.
   #. Load patterns created after the command are not affected, and vary with their time series as usual.
   #. Setting the time to 0.0 is usual before an earthquake analysis, so that its ground motion record starts at time 0.0.

.. admonition:: Example:

   The following example holds the loads constant and resets the time to **0.0**, which is the most common use of the command.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            loadConst -time 0.0

      .. tab:: Python

         .. code-block:: python

            ops.loadConst('-time', 0.0)

Code Developed by: |fmk|
