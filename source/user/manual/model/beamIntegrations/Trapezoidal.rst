.. _Trapezoidal-BeamIntegration:

Trapezoidal Integration
***********************

.. tabs::

   .. tab:: Tcl

      .. function:: beamIntegration Trapezoidal $tag $secTag $N

      .. function:: beamIntegration Trapezoidal $tag $N $secTag1 $secTag2 ... $secTagN

   .. tab:: Python

      .. code-block:: python

         ops.beamIntegration('Trapezoidal', tag, secTag, N)
         ops.beamIntegration('Trapezoidal', tag, N, *secTags)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $tag, |integer|, unique beam integration tag
   $secTag, |integer|, "tag of the section used at all the integration points (prismatic form)"
   $N, |integer|, number of integration points
   $secTag1 ... $secTagN, |integerList|, "the N section tags, one for each integration point, from end I to end J (non-prismatic form)"


.. rubric:: Discussion

This command is used to construct a Trapezoidal beamIntegration object. The :math:`N` points are equally spaced along the element, including a point at each end. The weights are :math:`\frac{1}{2(N-1)}` at the ends and :math:`\frac{1}{N-1}` at the interior points (the composite trapezoidal rule). The rule is exact only for linear functions, whatever the number of points.

With the non-prismatic form, a different section can be used at each integration point, e.g. to model a tapered member, or varying reinforcement, along the element.

.. note::

   #. As the rule is only exact for linear functions, the displacements of a force-based element are not computed exactly, even for linear-elastic response, e.g. the tip displacement of a cantilever with a tip load.

.. admonition:: Example:

   The following example creates a Trapezoidal integration with tag **1**, using section **1** at **5** integration points, and a non-prismatic Trapezoidal integration with tag **2**, using sections **1, 2, 2, 2, 1** at its **5** points.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            beamIntegration Trapezoidal 1 1 5
            beamIntegration Trapezoidal 2 5 1 2 2 2 1

      .. tab:: Python

         .. code-block:: python

            ops.beamIntegration('Trapezoidal', 1, 1, 5)

            secTags = [1, 2, 2, 2, 1]
            ops.beamIntegration('Trapezoidal', 2, len(secTags), *secTags)

Code Developed by: |mhs|
