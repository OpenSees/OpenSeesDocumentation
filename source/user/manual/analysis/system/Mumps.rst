.. _systemMumps:

Mumps System
************

.. tabs::

   .. tab:: Tcl

      .. function:: system Mumps

   .. tab:: Python

      .. code-block:: python

         ops.system('Mumps')


.. rubric:: Discussion

This command is used to construct a sparse linear system of equations which is solved using the `MUMPS <http://mumps-solver.org/>`_ parallel sparse direct solver [1]_ [2]_.

.. warning:: 

   This system is only available in the parallel applications, **OpenSeesSP** and **OpenSeesMP**, and their Python equivalents.

.. admonition:: Example:

   The following example creates a **Mumps** system.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            system Mumps

      .. tab:: Python

         .. code-block:: python

            ops.system('Mumps')

Code Developed by: |fmk|

.. [1] P. R. Amestoy, I. S. Duff, J. Koster and J.-Y. L'Excellent, "A fully asynchronous multifrontal solver using distributed dynamic scheduling", SIAM Journal on Matrix Analysis and Applications, 23(1), 15-41, 2001.
.. [2] P. R. Amestoy, A. Buttari, J.-Y. L'Excellent and T. Mary, "Performance and scalability of the block low-rank multifrontal factorization on multicore architectures", ACM Transactions on Mathematical Software, 45(1), 2:1-2:26, 2019.
