.. _systemSparseSYM:

SparseSYM System
****************

.. tabs::

   .. tab:: Tcl

      .. function:: system SparseSYM <$ordering>

   .. tab:: Python

      .. code-block:: python

         ops.system('SparseSYM', ordering)

.. csv-table:: 
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $ordering, |integer|, "how the equations are reordered to reduce fill-in: **1** minimum degree, **2** nested dissection, **3** reverse Cuthill-McKee (optional: default = 1)"


.. rubric:: Discussion

This command is used to construct a sparse linear system of equations for symmetric matrices, which is solved using a row-oriented sparse solution method [1]_.

.. note::

   #. The matrix must be symmetric. Unlike the **BandSPD** and **ProfileSPD** systems it need not be positive definite, i.e. it also works for negative definite matrices.
   #. The solver reorders the equations itself, so there is little point in using any numberer but **Plain**.
   #. Versions of OpenSees up to and including 2.2.0 used **SparseSPD** for this system. That name still works.

.. admonition:: Example:

   The following example creates a **SparseSYM** system.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            system SparseSYM

      .. tab:: Python

         .. code-block:: python

            ops.system('SparseSYM')

Code Developed by: `J. Peng <https://www.linkedin.com/in/james-peng-a6194b13/>`_

.. [1] Kincho H. Law and David R. McKay, "A Parallel Row-Oriented Sparse Solution Method for Finite Element Structural Analysis", International Journal for Numerical Methods in Engineering, 36:2895-2919, 1993.
