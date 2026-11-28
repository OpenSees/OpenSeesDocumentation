.. _systemBandSPD:

BandSPD System
**************

.. tabs::

   .. tab:: Tcl

      .. function:: system BandSPD

   .. tab:: Python

      .. code-block:: python

         ops.system('BandSPD')


.. rubric:: Discussion

This command is used to construct a BandSPD linear system of equations, for symmetric positive definite matrices that are banded. As the matrix is symmetric, only the diagonal and the terms within the band on one side of it are stored, in a one-dimensional array of size equal to the half-bandwidth plus one, times the number of equations. The equations are solved using the LAPACK routines DPBSV and DPBTRS.

An n×n matrix is a symmetric positive definite banded matrix if:

1. :math:`A_{i,j}=0 \quad\mbox{if}\quad j<i-k \quad\mbox{ or }\quad j>i+k; \quad k \ge 0.`

2. :math:`A_{i,j} = A_{j,i}`

3. :math:`y^T A y > 0` for all non-zero vectors :math:`y \in \mathbb{R}^n`.

The bandwidth of the matrix is :math:`2k + 1`.

For example, a symmetric 6-by-6 matrix with a half-bandwidth of 2:

.. math::

   \begin{bmatrix}
   A_{11} & A_{12} & A_{13} &   0  & \cdots & 0 \\
   & A_{22} & A_{23} & A_{24} & \ddots & \vdots \\
   &        & A_{33} & A_{34} & A_{35} & 0 \\
   &        &        & A_{44} & A_{45} & A_{46} \\
   & sym    &        &        & A_{55} & A_{56} \\
   &        &        &        &        & A_{66}
   \end{bmatrix}

is stored as follows:

.. math::

   \begin{bmatrix}
   A_{11} & A_{12} & A_{13} \\
   A_{22} & A_{23} & A_{24} \\
   A_{33} & A_{34} & A_{35} \\
   A_{44} & A_{45} & A_{46} \\
   A_{55} & A_{56} & 0 \\
   A_{66} & 0 & 0
   \end{bmatrix}

.. note::

   #. The matrix must be symmetric and positive definite. It cannot be used, for example, with elements or materials whose tangent is not symmetric, with the **Lagrange** constraint handler, or when the tangent stops being positive definite, e.g. after a structure loses its stiffness. Use :ref:`systemBandGeneral` or a sparse general system in these cases.
   #. The storage, and the time to solve, depend on the bandwidth, which depends on the numbering of the equations. Use a numberer that reduces the bandwidth, e.g. **RCM**.

.. admonition:: Example:

   The following example creates a **BandSPD** system.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            system BandSPD

      .. tab:: Python

         .. code-block:: python

            ops.system('BandSPD')

Code Developed by: |fmk|
