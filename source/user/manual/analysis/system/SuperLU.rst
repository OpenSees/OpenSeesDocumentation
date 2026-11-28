.. _systemSuperLU:

SuperLU System
**************

.. tabs::

   .. tab:: Tcl

      .. function:: system SuperLU <-permSpec $permSpec> <-symm>

   .. tab:: Python

      .. code-block:: python

         ops.system('SuperLU', '-permSpec', permSpec, '-symm')

.. csv-table:: 
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $permSpec, |integer|, "how SuperLU reorders the columns of the matrix: **0** none (the numbering of the :ref:`numberer` is used), **1** minimum degree ordering of :math:`A^T A`, **2** minimum degree ordering of :math:`A^T + A`, **3** approximate minimum degree column ordering (COLAMD) (optional: default = 1)"
   -symm, |string|, "the matrix is known to be symmetric, which SuperLU uses to choose its pivots (optional)"


.. rubric:: Discussion

This command is used to construct a SparseGEN linear system of equations, for sparse matrices that need not be symmetric, which is solved using the `SuperLU <https://portal.nersc.gov/project/sparse/superlu/>`_ library [1]_.

.. note::

   #. The command can also be given as **SparseGEN** or **SparseGeneral**.
   #. SuperLU reorders the equations itself (**permSpec** = 1 by default), so there is little point in using any numberer but **Plain**.
   #. In the Tcl interpreter of versions up to 3.8.0, **-permSpec** and **-symm** are not available and SuperLU does not reorder the equations (**permSpec** = 0), so a numberer that reduces fill-in, e.g. **RCM**, should be used.
   #. As the matrix does not need to be symmetric or positive definite, this system can be used with any element, material and constraint handler.

.. admonition:: Example:

   The following example creates a **SuperLU** system.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            system SuperLU

      .. tab:: Python

         .. code-block:: python

            ops.system('SuperLU')

Code Developed by: |fmk|

.. [1] James W. Demmel, Stanley C. Eisenstat, John R. Gilbert, Xiaoye S. Li and Joseph W. H. Liu, "A supernodal approach to sparse partial pivoting", SIAM J. Matrix Analysis and Applications, 20(3), 720-755, 1999.
