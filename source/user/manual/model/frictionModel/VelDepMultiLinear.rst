.. _VelDepMultiLinear:

Multi-Linear Velocity Dependent Friction
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

This command is used to construct a VelDepMultiLinear friction model object. The friction-velocity relationship is given by a multi-linear curve that is defined by a set of points. The slope given by the last two specified points on the positive velocity axis is extrapolated to infinite positive velocities. The coefficient of friction depends on the absolute value of the sliding velocity.

.. tabs::

   .. tab:: Tcl

      .. function:: frictionModel VelDepMultiLinear $frnTag -vel $velPoints -frn $frnPoints

   .. tab:: Python

      .. code-block:: python

         ops.frictionModel('VelDepMultiLinear', frnTag, '-vel', *velPoints, '-frn', *frnPoints)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $frnTag, |integer|, unique friction model tag
   $velPoints, |listFloat|, velocity points along the friction-velocity curve
   $frnPoints, |listFloat|, friction points along the friction-velocity curve

.. note::

   The velocity and friction points must be zero or positive (no negative values are allowed), the velocity points must be in increasing order, and the number of velocity points must be equal to the number of friction points. At least two points are required.

.. admonition:: Example

   A friction model in which the coefficient of friction increases linearly from 0.05 at zero velocity to 0.10 at a velocity of 0.1, and then to 0.12 at a velocity of 1.0.

   1. **Tcl Code**

   .. code-block:: tcl

      frictionModel VelDepMultiLinear 1 -vel 0.0 0.1 1.0 -frn 0.05 0.10 0.12

   2. **Python Code**

   .. code-block:: python

      ops.frictionModel('VelDepMultiLinear', 1, '-vel', 0.0, 0.1, 1.0, '-frn', 0.05, 0.10, 0.12)

Code Developed by: |andreas| at University of California, Berkeley.
