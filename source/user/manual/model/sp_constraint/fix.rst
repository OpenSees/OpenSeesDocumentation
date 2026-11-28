.. _fix:

fix Command
***********

This command is used to fix (constrain) one or more degrees-of-freedom at a node. It constructs a homogeneous single-point (SP) constraint, which holds the displacement of that degree-of-freedom at zero, for each degree-of-freedom flagged with a **1**.

.. tabs::

   .. tab:: Tcl

      .. function:: fix $nodeTag (ndf $constrValues)

   .. tab:: Python

      .. code-block:: python

         ops.fix(nodeTag, *constrValues)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $nodeTag, |integer|, unique tag identifying the node to be constrained
   $constrValues, |listInt|, "| **ndf** constraint values (0 or 1), one for each
   | degree-of-freedom at the node.
   | 0 unconstrained (free)
   | 1 constrained (fixed)"

.. note::

   #. The node must already exist in the domain, i.e. the **fix** command must come after the :ref:`node` command that creates it.
   #. The number of constraint values must equal the number of degrees-of-freedom at the node (the **ndf** of the most recent **model** command, or the value given with the ``-ndf`` option of the :ref:`node` command).
   #. A degree-of-freedom can only be fixed once. Using **fix** on a degree-of-freedom that is already constrained, by an earlier **fix** or by one of the :ref:`fixX`, :ref:`fixY` or :ref:`fixZ` commands, will result in an error. (The **fixX**, **fixY** and **fixZ** commands, by contrast, skip already constrained degrees-of-freedom without error.)
   #. The constraints are permanent: they are added to the domain and are not part of any load pattern. To impose a non-zero displacement, use the :ref:`Spload` command inside a load pattern.
   #. How the constraints are enforced in the system of equations is determined by the :ref:`constraints` command.

.. admonition:: Example:

   The following example adds boundary conditions to nodes **1** and **2** in a model with an **ndf** of **6**. Node **1** is fully fixed. Node **2** is constrained only in its second and fifth degrees-of-freedom.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            fix 1 1 1 1 1 1 1
            fix 2 0 1 0 0 1 0

      .. tab:: Python

         .. code-block:: python

            ops.fix(1, 1, 1, 1, 1, 1, 1)
            ops.fix(2, 0, 1, 0, 0, 1, 0)

Code Developed by: |fmk|
