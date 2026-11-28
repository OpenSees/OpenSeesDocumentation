.. _SFI_MVLEM:

SFI_MVLEM Element
^^^^^^^^^^^^^^^^^

This command is used to construct a two-dimensional Shear-Flexure Interaction Multiple-Vertical-Line-Element Model (SFI-MVLEM) element, which captures the interaction between the axial/flexural and the shear behavior of reinforced concrete structural walls and columns under cyclic loading.

.. tabs::

   .. tab:: Tcl

      .. function:: element SFI_MVLEM $eleTag $iNode $jNode $m $c -thick $thicknesses -width $widths -mat $matTags <-Coupling $coupling>

   .. tab:: Python

      .. code-block:: python

         ops.element('SFI_MVLEM', eleTag, iNode, jNode, m, c, '-thick', *thicknesses, '-width', *widths, '-mat', *matTags, <'-Coupling', coupling>)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $eleTag, |integer|, unique element object tag
   $iNode $jNode, |integer|, "end nodes, $iNode at the bottom and $jNode at the top of the element"
   $m, |integer|, number of macro-fibers (RC panels) across the wall
   $c, |float|, "location of the center of rotation from $iNode, as a fraction of the element height (0.4 is recommended)"
   $thicknesses, |listFloat|, the :math:`m` macro-fiber thicknesses
   $widths, |listFloat|, the :math:`m` macro-fiber widths
   $matTags, |listInt|, "the :math:`m` macro-fiber nDMaterial tags, defined with :ref:`FSAM <FSAM>`"
   $coupling, |integer|, "coupling between the stresses in the RC panels (optional: default = 0): 0 no coupling, as in the original formulation; 1 coupling between the axial stresses :math:`\sigma_x` and :math:`\sigma_y`; 2 coupling between all stresses, axial and shear"

.. rubric:: Discussion

The SFI_MVLEM element incorporates the two-dimensional RC panel behavior given by the Fixed-Strut-Angle Model (nDMaterial :ref:`FSAM <FSAM>`) into the macroscopic fiber-based :ref:`MVLEM <MVLEM>`. The interaction between the axial and shear behavior is captured in each RC panel (macro-fiber), which in turn gives the interaction between the shear and flexural behavior at the element level. The element has three degrees of freedom at each end node. It also creates :math:`m` internal nodes, one for each panel, with one degree of freedom each (the horizontal strain of the panel) and negative tags, and adds them to the domain; these enforce the equilibrium condition :math:`\sigma_x = 0` in each panel [1]_ [2]_ [3]_.

The three-dimensional version of the element is :ref:`SFI_MVLEM_3D <SFI_MVLEM_3D>`.

.. note::

   #. The element must be used in a model with ``-ndm 2 -ndf 3``, and the element must be vertical.
   #. The valid element recorder queries are **globalForce**, **Curvature**, **ShearDef** (shear deformation), and **RCPanel $i $arg1 ...**, the response of the FSAM material of panel $i, e.g. **RCPanel 1 panel_stress**.

.. admonition:: Example

   The following example defines a wall element with 8 macro-fibers, with the FSAM materials **1** (boundary elements) and **2** (web).

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            element SFI_MVLEM 1 1 2 8 0.4 -thick 6 6 6 6 6 6 6 6 -width 7.5 1.5 7.5 7.5 7.5 7.5 1.5 7.5 -mat 1 1 2 2 2 2 1 1

      .. tab:: Python

         .. code-block:: python

            ops.element('SFI_MVLEM', 1, 1, 2, 8, 0.4, '-thick', *[6]*8, '-width', 7.5, 1.5, 7.5, 7.5, 7.5, 7.5, 1.5, 7.5, '-mat', 1, 1, 2, 2, 2, 2, 1, 1)

.. [1] Kolozvari, K., Orakcal, K. and Wallace, J.W. "Modeling of Cyclic Shear-Flexure Interaction in Reinforced Concrete Structural Walls. I: Theory", Journal of Structural Engineering, ASCE, 141(5), 04014135, 2015.
.. [2] Kolozvari, K., Tran, T., Orakcal, K. and Wallace, J.W. "Modeling of Cyclic Shear-Flexure Interaction in Reinforced Concrete Structural Walls. II: Experimental Validation", Journal of Structural Engineering, ASCE, 141(5), 04014136, 2015.
.. [3] Kolozvari, K., Orakcal, K. and Wallace, J.W. "New OpenSees Models for Simulating Nonlinear Flexural and Coupled Shear-Flexural Behavior of RC Walls and Columns", Computers and Structures, 196, 246-262, 2018.

Code Developed by: Kristijan Kolozvari (CSU Fullerton), Kutay Orakcal (Bogazici University), Leonardo Massone (University of Chile) and John Wallace (UCLA)
