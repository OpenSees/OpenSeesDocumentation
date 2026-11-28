.. _RegularizedHinge-BeamIntegration:

RegularizedHinge Integration
****************************

.. tabs::

   .. tab:: Tcl

      .. function:: beamIntegration RegularizedHinge $tag $otherTag $lpI $zetaI $lpJ $zetaJ

   .. tab:: Python

      .. code-block:: python

         ops.beamIntegration('RegularizedHinge', tag, otherTag, lpI, zetaI, lpJ, zetaJ)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $tag, |integer|, unique beam integration tag
   $otherTag, |integer|, "tag of a previously defined distributed plasticity beamIntegration, e.g. Lobatto, whose points and sections are used"
   $lpI, |float|, "length of the plastic hinge at end I, i.e. the characteristic length over which softening localizes"
   $zetaI, |float|, "distance from end I of the additional integration point"
   $lpJ, |float|, length of the plastic hinge at end J
   $zetaJ, |float|, "distance from end J of the additional integration point"


.. rubric:: Discussion

This command is used to construct a RegularizedHinge beamIntegration object [1]_. It regularizes a distributed plasticity integration, so that, when the section response softens, the deformations localize over a specified length rather than over the length associated with the weight of the end integration point, which depends on the number of points.

Starting from the points of the other integration, an additional point is placed at distance :math:`\zeta` from each end. The weight of each end point is set to the hinge length :math:`l_p / L`, the new point takes the rest of the original end weight, and the weights of the interior points are recomputed so that the rule keeps its polynomial accuracy.

.. note::

   #. The other integration must have points at both ends, e.g. :ref:`Lobatto <Lobatto-BeamIntegration>`.
   #. Available in Python, and in Tcl from versions after 3.8.0.

.. admonition:: Example:

   The following example regularizes a five-point Lobatto integration of section **1**, with hinge lengths of **10.0** and additional points at **5.0** from each end.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            beamIntegration Lobatto 1 1 5
            beamIntegration RegularizedHinge 2 1 10.0 5.0 10.0 5.0

      .. tab:: Python

         .. code-block:: python

            ops.beamIntegration('Lobatto', 1, 1, 5)
            ops.beamIntegration('RegularizedHinge', 2, 1, 10.0, 5.0, 10.0, 5.0)

.. [1] Scott, M.H. and Hamutcuoglu, O.M. "Numerically Consistent Regularization of Force-Based Frame Elements", International Journal for Numerical Methods in Engineering, 76(10), 1612-1631, 2008.

Code Developed by: |mhs|
