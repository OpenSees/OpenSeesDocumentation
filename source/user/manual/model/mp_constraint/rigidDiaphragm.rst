.. _rigidDiaphragm:

rigidDiaphragm Command
**********************

This command is used to construct a number of multi-point constraints (MP_Constraints), one for each constrained node. Each constrains the in-plane degrees-of-freedom of a constrained node to move as if the node were joined to the retained node by a plane that is rigid in its own plane, such as a stiff floor slab.

.. tabs::

   .. tab:: Tcl

      .. function:: rigidDiaphragm $perpDirn $rNodeTag $cNodeTag1 <$cNodeTag2 ...>

   .. tab:: Python

      .. code-block:: python

         ops.rigidDiaphragm(perpDirn, rNodeTag, *cNodeTags)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $perpDirn, |integer|, "| direction perpendicular to the rigid plane:
   | **3**: X-Y plane, **2**: X-Z plane, **1**: Y-Z plane.
   | For 2d models see note 3."
   $rNodeTag, |integer|, tag of the retained (primary) node
   $cNodeTag1 $cNodeTag2 ..., |listInt|, tags of the constrained (secondary) nodes

.. note::

   #. The command works for 3d models with **ndf** = 6 and 2d models with **ndf** = 3. Constrained nodes that do not match the retained node in this are ignored, with a warning.
   #. In 3d, the two in-plane translations and the rotation about the perpendicular axis are constrained. For a diaphragm in the X-Y plane (**perpDirn** = 3), the constraint matrix relating the (**x**, **y**, **rz**) degrees-of-freedom (**1**, **2**, **6**) at a constrained node to those at the retained node is:

      .. math::

         \begin{bmatrix}
            1 & 0 & -\Delta Y \\
            0 & 1 & \Delta X \\
            0 & 0 & 1
         \end{bmatrix}

      where :math:`\Delta X` and :math:`\Delta Y` are the x and y coordinates of the constrained node minus those of the retained node. The constraint matrix is based on small rotations. A constrained node that does not lie in the plane of the retained node is still constrained, with a warning.

   #. In 2d, **perpDirn** = 3 constrains all three degrees-of-freedom using the matrix above. **perpDirn** = 1 or 2 instead constrains a single degree-of-freedom: the X (**1**) or Y (**2**) displacement of the constrained node is made equal to that of the retained node.
   #. The constraint handler chosen with the :ref:`constraints` command determines how the constraints are enforced.

.. admonition:: Example 1:

   The following example constrains nodes **4**, **5** and **6** of a 3d model to move as if in the same rigid X-Y plane as node **22**.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            rigidDiaphragm 3 22 4 5 6

      .. tab:: Python

         .. code-block:: python

            ops.rigidDiaphragm(3, 22, 4, 5, 6)

.. admonition:: Example 2: One-story 3d frame with a rigid floor

   This example is the bottom story of the three-story reinforced concrete frame of Example 5.1 in the OpenSees Examples Manual, with elastic columns and beams for simplicity. Units are kip, inch and second. The four columns are fixed at their bases (nodes **1** to **4**), using :ref:`fixZ` to fix all nodes at z = 0. A rigid floor connects the column tops (nodes **5** to **8**) to a retained node, **9**, at the center of the floor.

   .. figure:: rigidDiaphragm_example.svg
      :align: center
      :width: 80%
      :figclass: align-center

      One-story frame: the rigid floor ties nodes 5 to 8 to the retained node 9

   Some points to note:

   * The retained node **9** is not attached to any element. Its out-of-plane degrees-of-freedom (Z, RX, RY) are fixed, since the diaphragm does not constrain them and nothing else gives them stiffness.
   * The floor mass and its rotary inertia about the vertical axis are lumped at the retained node.
   * The eigenvalue analysis gives periods of 0.44 sec for the two translational modes (X and Y) and 0.23 sec for the torsional mode. Because the model has only three degrees-of-freedom with mass, the ``-fullGenLapack`` solver is used to obtain all three modes.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            # bottom story of Example 5.1 of the OpenSees Examples Manual,
            # originally developed by Silvia Mazzoni (Silvia's Brainery), with elastic elements
            # units: kip, inch, second

            model BasicBuilder -ndm 3 -ndf 6

            set h  144.0;  # story height
            set bx 240.0;  # bay width in X
            set by 240.0;  # bay width in Y

            # column base nodes
            node 1 [expr -$bx/2] [expr  $by/2] 0.0
            node 2 [expr  $bx/2] [expr  $by/2] 0.0
            node 3 [expr  $bx/2] [expr -$by/2] 0.0
            node 4 [expr -$bx/2] [expr -$by/2] 0.0

            # column top (floor) nodes
            node 5 [expr -$bx/2] [expr  $by/2] $h
            node 6 [expr  $bx/2] [expr  $by/2] $h
            node 7 [expr  $bx/2] [expr -$by/2] $h
            node 8 [expr -$bx/2] [expr -$by/2] $h

            # retained node at the center of the floor
            node 9 0.0 0.0 $h

            # fix the column bases, all nodes at z = 0
            fixZ 0.0 1 1 1 1 1 1

            # floor nodes 5-8 move with node 9 in the X-Y plane
            rigidDiaphragm 3 9 5 6 7 8

            # node 9 only carries the in-plane motion of the floor
            fix 9 0 0 1 1 1 0

            # elastic properties
            set E 3605.0;  # ksi
            set G [expr $E/2.4]

            # columns: 18 x 18
            set Ac 324.0
            set Ic 8748.0
            set Jc 14800.0
            geomTransf Linear 1 1 0 0
            element elasticBeamColumn 1 1 5 $Ac $E $G $Jc $Ic $Ic 1
            element elasticBeamColumn 2 2 6 $Ac $E $G $Jc $Ic $Ic 1
            element elasticBeamColumn 3 3 7 $Ac $E $G $Jc $Ic $Ic 1
            element elasticBeamColumn 4 4 8 $Ac $E $G $Jc $Ic $Ic 1

            # beams: 18 x 24, cracked
            set Ab  432.0
            set Ibz 10368.0
            set Iby 5832.0
            set Jb  28000.0
            geomTransf Linear 2 1 1 0
            element elasticBeamColumn 5 5 6 $Ab $E $G $Jb $Ibz $Iby 2
            element elasticBeamColumn 6 6 7 $Ab $E $G $Jb $Ibz $Iby 2
            element elasticBeamColumn 7 7 8 $Ab $E $G $Jb $Ibz $Iby 2
            element elasticBeamColumn 8 8 5 $Ab $E $G $Jb $Ibz $Iby 2

            # floor mass and rotary inertia lumped at the retained node
            set m 1.34;  # kip-sec^2/in
            set i [expr $m*($bx*$bx + $by*$by)/12.0]
            mass 9 $m $m 0.0 0.0 0.0 $i

            constraints Transformation
            set lambda [eigen -fullGenLapack 3]
            foreach l $lambda {
                puts "T = [expr 2*3.14159265/sqrt($l)]"
            }

      .. tab:: Python

         .. code-block:: python

            import math
            import openseespy.opensees as ops

            # bottom story of Example 5.1 of the OpenSees Examples Manual,
            # originally developed by Silvia Mazzoni (Silvia's Brainery), with elastic elements
            # units: kip, inch, second

            ops.model('basic', '-ndm', 3, '-ndf', 6)

            h  = 144.0  # story height
            bx = 240.0  # bay width in X
            by = 240.0  # bay width in Y

            # column base nodes
            ops.node(1, -bx/2,  by/2, 0.0)
            ops.node(2,  bx/2,  by/2, 0.0)
            ops.node(3,  bx/2, -by/2, 0.0)
            ops.node(4, -bx/2, -by/2, 0.0)

            # column top (floor) nodes
            ops.node(5, -bx/2,  by/2, h)
            ops.node(6,  bx/2,  by/2, h)
            ops.node(7,  bx/2, -by/2, h)
            ops.node(8, -bx/2, -by/2, h)

            # retained node at the center of the floor
            ops.node(9, 0.0, 0.0, h)

            # fix the column bases, all nodes at z = 0
            ops.fixZ(0.0, 1, 1, 1, 1, 1, 1)

            # floor nodes 5-8 move with node 9 in the X-Y plane
            ops.rigidDiaphragm(3, 9, 5, 6, 7, 8)

            # node 9 only carries the in-plane motion of the floor
            ops.fix(9, 0, 0, 1, 1, 1, 0)

            # elastic properties
            E = 3605.0  # ksi
            G = E/2.4

            # columns: 18 x 18
            Ac, Ic, Jc = 324.0, 8748.0, 14800.0
            ops.geomTransf('Linear', 1, 1, 0, 0)
            for tag, (iNode, jNode) in enumerate([(1, 5), (2, 6), (3, 7), (4, 8)], start=1):
                ops.element('elasticBeamColumn', tag, iNode, jNode, Ac, E, G, Jc, Ic, Ic, 1)

            # beams: 18 x 24, cracked
            Ab, Ibz, Iby, Jb = 432.0, 10368.0, 5832.0, 28000.0
            ops.geomTransf('Linear', 2, 1, 1, 0)
            for tag, (iNode, jNode) in enumerate([(5, 6), (6, 7), (7, 8), (8, 5)], start=5):
                ops.element('elasticBeamColumn', tag, iNode, jNode, Ab, E, G, Jb, Ibz, Iby, 2)

            # floor mass and rotary inertia lumped at the retained node
            m = 1.34  # kip-sec^2/in
            i = m*(bx*bx + by*by)/12.0
            ops.mass(9, m, m, 0.0, 0.0, 0.0, i)

            ops.constraints('Transformation')
            for lam in ops.eigen('-fullGenLapack', 3):
                print('T =', 2*math.pi/math.sqrt(lam))

Code Developed by: |fmk|
