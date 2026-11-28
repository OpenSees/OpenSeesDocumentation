.. _Lobatto-BeamIntegration:

Lobatto Integration
*******************

.. tabs::

   .. tab:: Tcl

      .. function:: beamIntegration Lobatto $tag $secTag $N

      .. function:: beamIntegration Lobatto $tag $N $secTag1 $secTag2 ... $secTagN

   .. tab:: Python

      .. code-block:: python

         ops.beamIntegration('Lobatto', tag, secTag, N)
         ops.beamIntegration('Lobatto', tag, N, *secTags)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $tag, |integer|, unique beam integration tag
   $secTag, |integer|, "tag of the section used at all the integration points (prismatic form)"
   $N, |integer|, number of integration points
   $secTag1 ... $secTagN, |integerList|, "the N section tags, one for each integration point, from end I to end J (non-prismatic form)"


.. rubric:: Discussion

This command is used to construct a Gauss-Lobatto beamIntegration object. Gauss-Lobatto integration is the most common approach for evaluating the response of :ref:`forceBeamColumn` elements [1]_, because it places an integration point at each end of the element, where the bending moments are largest in the absence of interior element loads.

The :math:`N` points include both ends of the element, and the rule is exact for polynomials of degree :math:`2N-3`. The locations and weights are tabulated in references on numerical analysis.

With the non-prismatic form, a different section can be used at each integration point, e.g. to model a tapered member, or varying reinforcement, along the element.

.. note::

   #. With 2 points, there are only the two end points, and the rule is the trapezoidal rule. Use at least 3 points; 4 to 6 are common.
   #. With distributed plasticity, softening at an end point localizes over the length associated with its weight, which decreases as :math:`N` increases.

.. admonition:: Example:

   The following example creates a Lobatto integration with tag **1**, using section **1** at **5** integration points, and a non-prismatic Lobatto integration with tag **2**, using sections **1, 2, 1** at its **3** points.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            beamIntegration Lobatto 1 1 5
            beamIntegration Lobatto 2 3 1 2 1

      .. tab:: Python

         .. code-block:: python

            ops.beamIntegration('Lobatto', 1, 1, 5)

            secTags = [1, 2, 1]
            ops.beamIntegration('Lobatto', 2, len(secTags), *secTags)

.. [1] Neuenhofer, A. and Filippou, F.C. "Evaluation of Nonlinear Frame Finite-Element Models", Journal of Structural Engineering, ASCE, 123(7), 958-966, 1997.

Code Developed by: |mhs|
