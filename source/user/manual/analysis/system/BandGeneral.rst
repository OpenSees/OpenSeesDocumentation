.. _systemBandGeneral:

BandGeneral System
******************

.. tabs::

   .. tab:: Tcl

      .. function:: system BandGeneral

   .. tab:: Python

      .. code-block:: python

         ops.system('BandGeneral')


.. rubric:: Discussion
	    
This command is used to construct a BandGeneral linear system of equations, for matrices that are banded but not necessarily symmetric. Only the terms within the band are stored, in a one-dimensional array of size equal to the bandwidth times the number of equations. The equations are solved using the LAPACK routines DGBSV and DGBTRS, with partial pivoting.

An n×n matrix :math:`A = (a_{i,j})` is a band matrix if all matrix elements are zero outside a diagonally bordered band whose range is determined by constants k1 and k2:

:math:`a_{i,j}=0 \quad\mbox{if}\quad j<i-k_1 \quad\mbox{ or }\quad j>i+k_2; \quad k_1, k_2 \ge 0.\ `

The quantities :math:`k_1` and :math:`k_2` are the left and right half-bandwidth, respectively. The bandwidth of the matrix is :math:`k_1 + k_2 + 1` and only the entries in the band are stored; the rest being implicitly zero.

For example, a 6-by-6 matrix with a bandwidth of 3:

.. math::

   \begin{bmatrix}
   B_{11} & B_{12} & 0 & \cdots & \cdots & 0 \\
   B_{21} & B_{22} & B_{23} & \ddots & \ddots & \vdots \\
    0     & B_{32} & B_{33} & B_{34} & \ddots & \vdots \\
    \vdots & \ddots & B_{43} & B_{44} & B_{45} & 0 \\
    \vdots & \ddots & \ddots & B_{54} & B_{55} & B_{56} \\
    0      & \cdots & \cdots & 0      & B_{65} & B_{66}
    \end{bmatrix}


is stored as the 6-by-3 matrix

.. math::

   \begin{bmatrix}
   0 & B_{11} & B_{12}\\
   B_{21} & B_{22} & B_{23} \\
   B_{32} & B_{33} & B_{34} \\
   B_{43} & B_{44} & B_{45} \\
   B_{54} & B_{55} & B_{56} \\
   B_{65} & B_{66} & 0
   \end{bmatrix}

.. note::

   #. The storage, and the time to solve, depend on the bandwidth, which depends on the numbering of the equations. Use a numberer that reduces the bandwidth, e.g. **RCM** (see the :ref:`numberer` command).
   #. As the matrix does not need to be symmetric or positive definite, this system can be used with any element, material and constraint handler.

.. admonition:: Example:

   The following example creates a **BandGeneral** system.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            system BandGeneral

      .. tab:: Python

         .. code-block:: python

            ops.system('BandGeneral')

Code Developed by: |fmk|
