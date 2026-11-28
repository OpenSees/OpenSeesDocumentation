.. _setTime:

setTime Command
***************

This command is used to set the time in the domain.

.. tabs::

   .. tab:: Tcl

      .. function:: setTime $time

   .. tab:: Python

      .. code-block:: python

         ops.setTime(time)

.. csv-table:: 
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $time, |float|, the new time in the domain

.. note::

   #. Both the current and the committed time are set.
   #. The load factors of the load patterns are not updated until the next analysis step. To also hold the loads constant, use :ref:`loadConst` with its **-time** option.

.. admonition:: Example:

   The following example sets the time in the domain to **0.0**.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            setTime 0.0

      .. tab:: Python

         .. code-block:: python

            ops.setTime(0.0)

Code Developed by: |fmk|
