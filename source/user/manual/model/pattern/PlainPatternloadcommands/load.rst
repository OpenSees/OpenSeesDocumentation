.. _load:

load Command
************

This command is used to construct a NodalLoad object, a set of reference forces applied at a node, and add it to the enclosing load pattern.

.. tabs::

   .. tab:: Tcl

      .. function:: load $nodeTag (ndf $loadValues) <-const> <-pattern $patternTag>

   .. tab:: Python

      .. code-block:: python

         ops.load(nodeTag, *loadValues, '-const', '-pattern', patternTag)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $nodeTag, |integer|, tag of the node on which the loads act
   $loadValues, |listFloat|, "**ndf** reference load values, one for each degree-of-freedom at the node"
   -const, |string|, the load is not scaled by the load factor of the pattern (optional)
   $patternTag, |integer|, add the load to the pattern with this tag instead of the enclosing one (optional)

.. note::

   #. The load values are **reference** values. The load actually applied to the node at time :math:`t` is the reference value times the load factor :math:`\lambda(t)` from the pattern's :ref:`timeSeries`, times the pattern's constant factor.
   #. In Tcl, **load** commands are placed inside the curly brackets of the :ref:`plainPattern` command. In Python, a **load** command is added to the most recently created pattern.

.. admonition:: Example:

   The following example creates a **Linear** time series and a **Plain** load pattern that applies reference loads of **(0.0, -50.0, 0.0)** at node **3** and **(50.0, -100.0, 0.0)** at node **4**, in a model with an **ndf** of **3**.

   1. **Tcl Code**

   .. code-block:: tcl

      timeSeries Linear 2
      pattern Plain 1 2 {
          load 3  0.0  -50.0 0.0
          load 4 50.0 -100.0 0.0
      }

   2. **Python Code**

   .. code-block:: python

      ops.timeSeries('Linear', 2)
      ops.pattern('Plain', 1, 2)
      ops.load(3,  0.0,  -50.0, 0.0)
      ops.load(4, 50.0, -100.0, 0.0)

Code Developed by: |fmk|
