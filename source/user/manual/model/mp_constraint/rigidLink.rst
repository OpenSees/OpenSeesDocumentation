.. _rigidLink:

rigidLink Command
*****************

This command is used to construct a single multi-point constraint (MP_Constraint) that connects a constrained node to a retained node as if by a rigid bar or a rigid beam.

.. tabs::

   .. tab:: Tcl

      .. function:: rigidLink $type $rNodeTag $cNodeTag

   .. tab:: Python

      .. code-block:: python

         ops.rigidLink(type, rNodeTag, cNodeTag)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $type, |string|, "| type of rigid link:
   | **bar**: only the translational degrees-of-freedom are constrained, to be the same as those at the retained node.
   | **beam**: both the translational and rotational degrees-of-freedom are constrained."
   $rNodeTag, |integer|, tag of the retained (primary) node
   $cNodeTag, |integer|, tag of the constrained (secondary) node

.. note::

   #. The retained node's degrees-of-freedom stay in the system of equations. Whether the constrained node's degrees-of-freedom do depends on the :ref:`constraints` handler.
   #. Both nodes must exist, have the same number of coordinates, and have the same **ndf**, which must be at least **ndm**.
   #. For a **beam** link, the constraint matrix :math:`C_{cr}` relating the response at the constrained node to the response at the retained node, :math:`U_c = C_{cr} U_r`, is based on small rotations. For 3d problems (**ndf** = 6) it is:

      .. math::

         \begin{bmatrix}
            1 & 0 & 0 & 0 & \Delta Z & -\Delta Y \\
            0 & 1 & 0 & -\Delta Z & 0 & \Delta X \\
            0 & 0 & 1 & \Delta Y & -\Delta X & 0 \\
            0 & 0 & 0 & 1 & 0 & 0 \\
            0 & 0 & 0 & 0 & 1 & 0 \\
            0 & 0 & 0 & 0 & 0 & 1
         \end{bmatrix}

      and for 2d problems (**ndf** = 3) it is:

      .. math::

         \begin{bmatrix}
            1 & 0 & -\Delta Y \\
            0 & 1 & \Delta X \\
            0 & 0 & 1
         \end{bmatrix}

      where :math:`\Delta X`, :math:`\Delta Y` and :math:`\Delta Z` are the coordinates of the constrained node minus those of the retained node.

   #. For a **bar** link, the constraint matrix is the identity matrix, relating only the **ndm** translational degrees-of-freedom. The same constraint can be created with the :ref:`equalDOF` command, e.g. ``equalDOF $rNodeTag $cNodeTag 1 2 3`` in 3d.

.. admonition:: Example:

   The following example constrains node **3** to follow node **2** as if the two were joined by a rigid beam.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            rigidLink beam 2 3

      .. tab:: Python

         .. code-block:: python

            ops.rigidLink('beam', 2, 3)

Code Developed by: |fmk|
