.. _systemUmfpack:

Umfpack System
**************

.. tabs::

   .. tab:: Tcl

      .. function:: system Umfpack <-useLongIndices>

   .. tab:: Python

      .. code-block:: python

         ops.system('Umfpack', '-useLongIndices')

.. csv-table:: 
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   -useLongIndices, |string|, "use 64-bit (long) integer indices, needed for very large systems (optional)"


.. rubric:: Discussion

This command is used to construct a sparse linear system of equations, for matrices that need not be symmetric, which is solved using the `UMFPACK <https://people.engr.tamu.edu/davis/suitesparse.html>`_ library [1]_ [2]_ [3]_ [4]_.

.. note::

   #. The command can also be given as **UmfPack**.
   #. UMFPACK reorders the equations itself to reduce fill-in, so there is little point in using any numberer but **Plain**.
   #. As the matrix does not need to be symmetric or positive definite, this system can be used with any element, material and constraint handler. It is a good general-purpose choice for large models.
   #. Options ``-lvalueFact``, ``-factorOnce`` and ``-printTime`` given in older scripts are accepted by Tcl but have no effect.
   #. In the Tcl interpreter of versions up to 3.8.0, **-useLongIndices** is not available.

.. admonition:: Example:

   The following example creates an **Umfpack** system.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            system Umfpack

      .. tab:: Python

         .. code-block:: python

            ops.system('Umfpack')

Code Developed by: |fmk|

.. [1] T. A. Davis, "A column pre-ordering strategy for the unsymmetric-pattern multifrontal method", ACM Transactions on Mathematical Software, 30(2), 165-195, 2004.
.. [2] T. A. Davis, "Algorithm 832: UMFPACK, an unsymmetric-pattern multifrontal method", ACM Transactions on Mathematical Software, 30(2), 196-199, 2004.
.. [3] T. A. Davis and I. S. Duff, "A combined unifrontal/multifrontal method for unsymmetric sparse matrices", ACM Transactions on Mathematical Software, 25(1), 1-19, 1999.
.. [4] T. A. Davis and I. S. Duff, "An unsymmetric-pattern multifrontal method for sparse LU factorization", SIAM Journal on Matrix Analysis and Applications, 18(1), 140-158, 1997.
