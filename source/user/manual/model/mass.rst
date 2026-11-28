.. _mass:

mass Command
************

This command is used to set the mass at a node that already exists. The mass is lumped: one value is given for each degree-of-freedom, and they form a diagonal mass matrix.

.. tabs::

   .. tab:: Tcl

      .. function:: mass $nodeTag (ndf $massValues)

   .. tab:: Python

      .. code-block:: python

         ops.mass(nodeTag, *massValues)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $nodeTag, |integer|, tag of the node
   $massValues, |listFloat|, "**ndf** mass values, one for each degree-of-freedom at the node, e.g. the translational masses followed by the rotational inertias"

.. note::

   #. The number of mass values must equal the number of degrees-of-freedom at the node. In Python, missing values are taken as 0.0.
   #. The command **replaces** any mass already set at the node, by an earlier **mass** command or by the ``-mass`` option of the :ref:`node` command. It does not add to it.
   #. Mass can also be given when the node is created, with the ``-mass`` option of the :ref:`node` command, and is also contributed by elements that have a mass density.
   #. Mass is needed for transient and eigenvalue analyses, and for the inertia forces of a :ref:`uniformExcitation` pattern. A degree-of-freedom with no mass has no inertia.

.. admonition:: Example:

   The following example, for a 3d model with an **ndf** of **6**, sets a mass of **2.5** in the x and y directions at node **2**, and a rotational inertia of **100.0** about the z axis.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            mass 2 2.5 2.5 0.0 0.0 0.0 100.0

      .. tab:: Python

         .. code-block:: python

            ops.mass(2, 2.5, 2.5, 0.0, 0.0, 0.0, 100.0)

Code Developed by: |fmk|
