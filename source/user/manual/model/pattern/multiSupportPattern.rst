.. _multisupportExcitation:

MultipleSupport Pattern
***********************

This command is used to construct a MultipleSupport load pattern, which allows the same or different ground motions to be imposed at different supports of the model. The motion is imposed using single-point constraints, which take their values from ground motions created by the user. It is used, for example, for long bridges, where the ground motion differs between supports.

.. tabs::

   .. tab:: Tcl

      .. function:: pattern MultipleSupport $patternTag {groundMotion and imposedMotion commands}

   .. tab:: Python

      .. code-block:: python

         ops.pattern('MultipleSupport', patternTag)
         # groundMotion and imposedMotion commands that follow are added to this pattern

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $patternTag, |integer|, unique tag among load patterns

The pattern contains two kinds of objects, created by commands given inside it:

.. toctree::
   :maxdepth: 1

   groundmotion/groundMotion
   groundmotion/imposedMotion

* :ref:`groundMotion` creates a GroundMotion object, defined by acceleration, velocity and/or displacement time series.
* :ref:`imposedMotion` creates an ImposedMotionSP constraint, which imposes the displacement of a ground motion on one degree-of-freedom at a node.

.. warning::

   The responses obtained at the nodes for this type of excitation are **ABSOLUTE** values, not values relative to the ground as for a :ref:`uniformExcitation` pattern. This is because the motion is applied by imposing the total displacement at the supports.

.. note::

   #. When the constraint is enforced, the imposed value is the **displacement** of the ground motion. If the ground motion is given only by an acceleration (or velocity) record, the displacement is obtained by numerical integration, which for an earthquake record can give a displacement history that drifts. For earthquake records it is therefore best to give the displacement record directly.
   #. The degrees-of-freedom that have an **imposedMotion** must not also be fixed with :ref:`fix`.
   #. In Tcl the type can also be given as **MultiSupport** or **MultipleSupportExcitation**. In Python only **MultipleSupport** is accepted.
   #. The constraint handler chosen with the :ref:`constraints` command must support non-homogeneous single-point constraints, e.g. **Transformation**, **Penalty** or **Lagrange**.

.. admonition:: Example:

   The following example creates a **MultipleSupport** pattern with tag **1** that imposes the displacement of ground motion **101** on nodes **1**, **4** and **7**, in the **1** direction. The displacement of the ground motion is given by the **Path** time series with tag **3**.

   1. **Tcl Code**

   .. code-block:: tcl

      timeSeries Path 3 -dt 0.02 -filePath elCentroDisp.dat
      pattern MultipleSupport 1 {
          groundMotion 101 Plain -disp 3
          imposedMotion 1 1 101
          imposedMotion 4 1 101
          imposedMotion 7 1 101
      }

   2. **Python Code**

   .. code-block:: python

      ops.timeSeries('Path', 3, '-dt', 0.02, '-filePath', 'elCentroDisp.dat')
      ops.pattern('MultipleSupport', 1)
      ops.groundMotion(101, 'Plain', '-disp', 3)
      ops.imposedMotion(1, 1, 101)
      ops.imposedMotion(4, 1, 101)
      ops.imposedMotion(7, 1, 101)

The figure shows the classes involved. A MultipleSupport pattern contains the GroundMotion objects and the ImposedMotionSP constraints created by the :ref:`groundMotion` and :ref:`imposedMotion` commands. Each ImposedMotionSP is a type of SP_Constraint that uses one GroundMotion, and each GroundMotion uses up to three :ref:`timeSeries` objects and an integrator to obtain the displacement.

.. figure:: figures/MultipleSupportClasses.svg
   :align: center
   :width: 90%
   :figclass: align-center

   Class diagram of a MultipleSupport load pattern

Code Developed by: |fmk|
