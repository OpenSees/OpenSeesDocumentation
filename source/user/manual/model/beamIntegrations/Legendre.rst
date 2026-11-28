.. _Legendre-BeamIntegration:

Legendre Integration
********************

.. tabs::

   .. tab:: Tcl

      .. function:: beamIntegration Legendre $tag $secTag $N

      .. function:: beamIntegration Legendre $tag $N $secTag1 $secTag2 ... $secTagN

   .. tab:: Python

      .. code-block:: python

         ops.beamIntegration('Legendre', tag, secTag, N)
         ops.beamIntegration('Legendre', tag, N, *secTags)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $tag, |integer|, unique beam integration tag
   $secTag, |integer|, "tag of the section used at all the integration points (prismatic form)"
   $N, |integer|, number of integration points
   $secTag1 ... $secTagN, |integerList|, "the N section tags, one for each integration point, from end I to end J (non-prismatic form)"


.. rubric:: Discussion

This command is used to construct a Gauss-Legendre beamIntegration object. The :math:`N` points are all in the interior of the element, and the rule is exact for polynomials of degree :math:`2N-1`, the most accurate for a given number of points. It is, however, not common in force-based elements, as there are no integration points at the element ends, where the bending moments are usually largest, so yielding there is not captured directly.

The locations and weights are tabulated in references on numerical analysis.

With the non-prismatic form, a different section can be used at each integration point, e.g. to model a tapered member, or varying reinforcement, along the element.

.. note::

   #. Gauss-Legendre integration is the usual choice for :ref:`dispBeamColumn` elements, where the curvature is interpolated from the displacements, and the end sections are not critical.

.. admonition:: Example:

   The following example creates a Legendre integration with tag **1**, using section **1** at **3** integration points, and a non-prismatic Legendre integration with tag **2**, using sections **1, 2, 2, 1** at its **4** points.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            beamIntegration Legendre 1 1 3
            beamIntegration Legendre 2 4 1 2 2 1

      .. tab:: Python

         .. code-block:: python

            ops.beamIntegration('Legendre', 1, 1, 3)

            secTags = [1, 2, 2, 1]
            ops.beamIntegration('Legendre', 2, len(secTags), *secTags)

Code Developed by: |mhs|
