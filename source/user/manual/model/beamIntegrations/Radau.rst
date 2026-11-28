.. _Radau-BeamIntegration:

Radau Integration
*****************

.. tabs::

   .. tab:: Tcl

      .. function:: beamIntegration Radau $tag $secTag $N

      .. function:: beamIntegration Radau $tag $N $secTag1 $secTag2 ... $secTagN

   .. tab:: Python

      .. code-block:: python

         ops.beamIntegration('Radau', tag, secTag, N)
         ops.beamIntegration('Radau', tag, N, *secTags)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $tag, |integer|, unique beam integration tag
   $secTag, |integer|, "tag of the section used at all the integration points (prismatic form)"
   $N, |integer|, number of integration points
   $secTag1 ... $secTagN, |integerList|, "the N section tags, one for each integration point, from end I to end J (non-prismatic form)"


.. rubric:: Discussion

This command is used to construct a Gauss-Radau beamIntegration object. One of the :math:`N` points is at end I of the element, the others in its interior, and the rule is exact for polynomials of degree :math:`2N-2`. The locations and weights are tabulated in references on numerical analysis.

Gauss-Radau integration is not common in force-based elements, as it places an integration point at only one end of the element. It forms, however, the basis of the plastic hinge integration methods, e.g. :ref:`HingeRadau <HingeRadau-BeamIntegration>`.

With the non-prismatic form, a different section can be used at each integration point, e.g. to model a tapered member, or varying reinforcement, along the element.

.. admonition:: Example:

   The following example creates a Radau integration with tag **1**, using section **1** at **3** integration points, and a non-prismatic Radau integration with tag **2**, using sections **1, 2, 2** at its **3** points.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            beamIntegration Radau 1 1 3
            beamIntegration Radau 2 3 1 2 2

      .. tab:: Python

         .. code-block:: python

            ops.beamIntegration('Radau', 1, 1, 3)

            secTags = [1, 2, 2]
            ops.beamIntegration('Radau', 2, len(secTags), *secTags)

Code Developed by: |mhs|
