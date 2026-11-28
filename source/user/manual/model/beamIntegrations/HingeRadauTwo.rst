.. _HingeRadauTwo-BeamIntegration:

HingeRadauTwo Integration
*************************

.. tabs::

   .. tab:: Tcl

      .. function:: beamIntegration HingeRadauTwo $tag $secTagI $lpI $secTagJ $lpJ $secTagE

   .. tab:: Python

      .. code-block:: python

         ops.beamIntegration('HingeRadauTwo', tag, secTagI, lpI, secTagJ, lpJ, secTagE)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $tag, |integer|, unique beam integration tag
   $secTagI, |integer|, tag of the section of the plastic hinge at end I
   $lpI, |float|, length of the plastic hinge at end I
   $secTagJ, |integer|, tag of the section of the plastic hinge at end J
   $lpJ, |float|, length of the plastic hinge at end J
   $secTagE, |integer|, "tag of the section of the element interior, usually linear-elastic"


.. rubric:: Discussion

This command is used to construct a HingeRadauTwo beamIntegration object, for a plastic hinge element [1]_: material nonlinearity is confined to hinge regions of length :math:`l_{pI}` and :math:`l_{pJ}` at the element ends, whose response is given by the hinge sections, while the element interior uses the section **$secTagE**, typically linear-elastic, although this is not necessary. The interior is integrated with two-point Gauss-Legendre integration.

In each hinge region, a two-point Gauss-Radau rule is used, which places an integration point at the element end, and another at :math:`\frac{2}{3}` of the hinge length inside the element. This represents linear curvature distributions exactly; however, the characteristic length for softening plastic hinges is not equal to the assumed plastic hinge length, but to :math:`\frac{1}{4}` of it, the weight of the end point.

.. note::

   #. The hinge sections are usually fiber sections, or moment-curvature sections. The hinge lengths are typically estimated from empirical expressions.
   #. Use :ref:`HingeRadau <HingeRadau-BeamIntegration>` if the hinge response softens.

.. admonition:: Example:

   The following example creates a HingeRadauTwo integration with hinge section **1** and a hinge length of **10.0** at both ends, and elastic section **2** in the interior.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            beamIntegration HingeRadauTwo 1 1 10.0 1 10.0 2

      .. tab:: Python

         .. code-block:: python

            ops.beamIntegration('HingeRadauTwo', 1, 1, 10.0, 1, 10.0, 2)

.. [1] Scott, M.H. and Fenves, G.L. "Plastic Hinge Integration Methods for Force-Based Beam-Column Elements", Journal of Structural Engineering, ASCE, 132(2), 244-252, 2006.

Code Developed by: |mhs|
