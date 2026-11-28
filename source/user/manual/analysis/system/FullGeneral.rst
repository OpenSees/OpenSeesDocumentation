.. _systemFullGeneral:

FullGeneral System
******************

.. tabs::

   .. tab:: Tcl

      .. function:: system FullGeneral

   .. tab:: Python

      .. code-block:: python

         ops.system('FullGeneral')


.. rubric:: Discussion

This command is used to construct a FullGeneral linear system of equations. The whole n×n matrix is stored, with no attempt to save space, and the equations are solved using the LAPACK routines DGESV and DGETRS.

.. warning::

   This system should almost never be used in production. It needs far more memory than the other systems, as the storage grows with the square of the number of equations, and it takes much longer to solve.

.. note::

   #. It is needed to print or return the whole matrix of the system with the :ref:`printA` command.
   #. As all the terms of the matrix are stored, it is the only system to which the full modal damping matrix of the :ref:`modalDamping` command is added.

.. admonition:: Example:

   The following example creates a **FullGeneral** system.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            system FullGeneral

      .. tab:: Python

         .. code-block:: python

            ops.system('FullGeneral')

Code Developed by: |fmk|
