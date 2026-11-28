.. _CompositeSimpson-BeamIntegration:

CompositeSimpson Integration
****************************

.. tabs::

   .. tab:: Tcl

      .. function:: beamIntegration CompositeSimpson $tag $secTag $N

      .. function:: beamIntegration CompositeSimpson $tag $N $secTag1 $secTag2 ... $secTagN

   .. tab:: Python

      .. code-block:: python

         ops.beamIntegration('CompositeSimpson', tag, secTag, N)
         ops.beamIntegration('CompositeSimpson', tag, N, *secTags)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $tag, |integer|, unique beam integration tag
   $secTag, |integer|, "tag of the section used at all the integration points (prismatic form)"
   $N, |integer|, number of integration points
   $secTag1 ... $secTagN, |integerList|, "the N section tags, one for each integration point, from end I to end J (non-prismatic form)"


.. rubric:: Discussion

This command is used to construct a CompositeSimpson beamIntegration object. The :math:`N` points are equally spaced along the element, including a point at each end, and the weights are those of the composite Simpson's rule: :math:`\frac{h}{3}` at the ends, and alternately :math:`\frac{4h}{3}` and :math:`\frac{2h}{3}` at the interior points, where :math:`h = \frac{1}{N-1}`. The rule is exact for polynomials of degree 3.

With the non-prismatic form, a different section can be used at each integration point, e.g. to model a tapered member, or varying reinforcement, along the element.

.. note::

   #. The number of points, :math:`N`, must be odd.
   #. **Simpson** is another name for this integration (Python, and Tcl from versions after 3.8.0).

.. admonition:: Example:

   The following example creates a CompositeSimpson integration with tag **1**, using section **1** at **5** integration points, and a non-prismatic CompositeSimpson integration with tag **2**, using sections **1, 2, 2, 2, 1** at its **5** points.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            beamIntegration CompositeSimpson 1 1 5
            beamIntegration CompositeSimpson 2 5 1 2 2 2 1

      .. tab:: Python

         .. code-block:: python

            ops.beamIntegration('CompositeSimpson', 1, 1, 5)

            secTags = [1, 2, 2, 2, 1]
            ops.beamIntegration('CompositeSimpson', 2, len(secTags), *secTags)

Code Developed by: |mhs|
