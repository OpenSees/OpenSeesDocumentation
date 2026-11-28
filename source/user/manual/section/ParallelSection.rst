.. _ParallelSection:

Parallel Section
****************

.. tabs::

   .. tab:: Tcl

      .. function:: section Parallel $secTag $secTag1 $secTag2 ...

   .. tab:: Python

      .. code-block:: python

         ops.section('Parallel', secTag, secTag1, secTag2, ...)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $secTag, |integer|, unique section tag
   $secTag1 $secTag2 ..., |integerList|, tags of the previously defined sections that act in parallel


.. rubric:: Discussion

This command is used to construct a section made of two or more sections acting in parallel: every component section is given the same section deformations, and the section forces and stiffnesses are the sums of those of the components. Each component contributes only to the response components (P, Mz, My, ...) it has.

.. admonition:: Example:

   The following example combines sections **1** and **2** in parallel.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            section Parallel 3 1 2

      .. tab:: Python

         .. code-block:: python

            ops.section('Parallel', 3, 1, 2)

Code Developed by: |mhs|
