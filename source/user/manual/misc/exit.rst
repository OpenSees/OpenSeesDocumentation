.. _exit:

exit Command
************

This command is used to exit the program in a controlled way. It removes all the objects in the model, which ensures that files are closed and, in parallel versions of OpenSees, that the processes are shut down correctly.

.. tabs::

   .. tab:: Tcl

      .. describe:: exit

   .. tab:: Python

      Not available in the Python interpreter.

.. note::

   This command is only available in the Tcl interpreter. In Python, call ``ops.wipe()`` before the script ends, so that the recorders are closed and their files are complete.

.. admonition:: Example:

   .. code-block:: tcl

      exit

Code Developed by: |fmk|
