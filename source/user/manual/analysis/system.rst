.. _system:

system Command
**************

This command is used to construct the LinearSOE and LinearSolver objects, which store and solve the system of linear equations, :math:`\mathbf{A} \mathbf{x} = \mathbf{b}`, at each iteration of the analysis.

.. tabs::

   .. tab:: Tcl

      .. function:: system $systemType $arg1 ...

   .. tab:: Python

      .. code-block:: python

         ops.system(systemType, *args)

The type of system created, and the additional arguments required, depend on **$systemType**:

.. toctree::
   :maxdepth: 1

   system/BandGeneral
   system/BandSPD
   system/ProfileSPD
   system/SuperLU
   system/Umfpack
   system/FullGeneral
   system/SparseSYM
   system/Mumps
   system/Diagonal
   system/PythonSparse

.. rubric:: Choosing a system

The systems differ in how the matrix is stored, which determines the memory needed and the time to solve, and in the kind of matrix they can solve:

.. csv-table::
   :header: "System", "Matrix", "Storage", "Notes"
   :widths: 15, 25, 20, 40

   :ref:`systemBandGeneral`, any, banded, "use a numberer that reduces the bandwidth, e.g. **RCM**"
   :ref:`systemBandSPD`, symmetric positive definite, banded, "use a numberer that reduces the bandwidth, e.g. **RCM**"
   :ref:`systemProfileSPD`, symmetric positive definite, profile (skyline), "the default; use a numberer that reduces the profile, e.g. **RCM**"
   :ref:`systemSparseSYM`, symmetric, sparse, reorders the equations itself
   :ref:`systemUmfpack`, any, sparse, "reorders the equations itself; a good general-purpose choice for large models"
   :ref:`systemSuperLU`, any, sparse, reorders the equations itself
   :ref:`systemFullGeneral`, any, full, "only for small models, e.g. to print the matrix with :ref:`printA`"
   :ref:`systemDiagonal`, diagonal, diagonal, explicit dynamic analysis with a lumped mass matrix
   :ref:`systemMumps`, any, sparse, parallel applications only

.. note::

   #. The systems for symmetric positive definite matrices (**BandSPD** and **ProfileSPD**) cannot be used when the matrix is not symmetric, e.g. with some elements, materials and geometric transformations, or with the **Lagrange** constraint handler, or when it stops being positive definite, e.g. when the structure loses its stiffness. Use one of the systems for any matrix in these cases.
   #. If no system has been created when the :ref:`analysis` command is given, a **ProfileSPD** system is used.
