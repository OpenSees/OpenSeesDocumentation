.. _systemProfileSPD:

ProfileSPD System
*****************

.. tabs::

   .. tab:: Tcl

      .. function:: system ProfileSPD

   .. tab:: Python

      .. code-block:: python

         ops.system('ProfileSPD')


.. rubric:: Discussion

This command is used to construct a ProfileSPD linear system of equations, for symmetric positive definite matrices. The matrix is stored in a one-dimensional array using a skyline (profile) storage scheme, which stores less than a banded scheme when the bandwidth varies from column to column. It is the default system if none is specified.

An n×n matrix :math:`A` is symmetric positive definite if:

1. :math:`a_{i,j} = a_{j,i}`
2. :math:`y^T A y > 0` for all non-zero vectors :math:`y \in \mathbb{R}^n`.

In the skyline (or profile) storage scheme, only the entries of each column from the first non-zero entry down to the diagonal are stored. As no reordering of the rows is needed in Gaussian elimination of an SPD matrix, no non-zero entries are created outside this area during the solution.

For example, a symmetric 5-by-5 matrix with the structure shown below:

.. math::

     \begin{bmatrix}
     A_{11} & A_{12} & 0      &   0    & 0     \\
     & A_{22}  & A_{23}  &  0     & A_{25} \\
     &         & A_{33}  & 0      & 0     \\
     &         &         & A_{44} & A_{45} \\
     & sym     &         &        & A_{55} 
     \end{bmatrix}

The matrix is stored as 1-d array

.. math::

   \begin{bmatrix}
   A_{11} & A_{12} & A_{22} & A_{23} & A_{33} & A_{44} & A_{25} &  0 & A_{45} & A_{55} 
   \end{bmatrix}

with a further array containing indices of diagonal elements:

.. math::

   \begin{bmatrix}
   1 & 3 & 5 & 6 & 10 
   \end{bmatrix}

.. note::

   #. The matrix must be symmetric and positive definite. It cannot be used, for example, with elements or materials whose tangent is not symmetric, with the **Lagrange** constraint handler, or when the tangent stops being positive definite. Use :ref:`systemBandGeneral` or a sparse general system in these cases.
   #. The storage, and the time to solve, depend on the profile, which depends on the numbering of the equations. Use a numberer that reduces the profile, e.g. **RCM**.

.. admonition:: Example:

   The following example creates a **ProfileSPD** system.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            system ProfileSPD

      .. tab:: Python

         .. code-block:: python

            ops.system('ProfileSPD')

Code Developed by: |fmk|
