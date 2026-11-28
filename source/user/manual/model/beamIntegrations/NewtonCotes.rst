.. _NewtonCotes-BeamIntegration:

NewtonCotes Integration
***********************

.. tabs::

   .. tab:: Tcl

      .. function:: beamIntegration NewtonCotes $tag $secTag $N

      .. function:: beamIntegration NewtonCotes $tag $N $secTag1 $secTag2 ... $secTagN

   .. tab:: Python

      .. code-block:: python

         ops.beamIntegration('NewtonCotes', tag, secTag, N)
         ops.beamIntegration('NewtonCotes', tag, N, *secTags)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $tag, |integer|, unique beam integration tag
   $secTag, |integer|, "tag of the section used at all the integration points (prismatic form)"
   $N, |integer|, number of integration points
   $secTag1 ... $secTagN, |integerList|, "the N section tags, one for each integration point, from end I to end J (non-prismatic form)"


.. rubric:: Discussion

This command is used to construct a Newton-Cotes beamIntegration object. The :math:`N` points are equally spaced along the element, including a point at each end, and the weights are those of the closed Newton-Cotes formulas, tabulated in references on numerical analysis. The rule is exact for polynomials of degree :math:`N-1` (:math:`N` for odd :math:`N`).

With the non-prismatic form, a different section can be used at each integration point, e.g. to model a tapered member, or varying reinforcement, along the element.

.. note::

   #. For large :math:`N`, Newton-Cotes weights become negative, and the rule is not well suited to nonlinear analysis. Use a small number of points, or :ref:`Lobatto <Lobatto-BeamIntegration>` integration.
   #. In the Tcl interpreter of versions up to 3.8.0, the type had to be given misspelled, as **NewtoCotes**.

.. admonition:: Example:

   The following example creates a NewtonCotes integration with tag **1**, using section **1** at **5** integration points, and a non-prismatic NewtonCotes integration with tag **2**, using sections **1, 2, 2, 2, 1** at its **5** points.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            beamIntegration NewtonCotes 1 1 5
            beamIntegration NewtonCotes 2 5 1 2 2 2 1

      .. tab:: Python

         .. code-block:: python

            ops.beamIntegration('NewtonCotes', 1, 1, 5)

            secTags = [1, 2, 2, 2, 1]
            ops.beamIntegration('NewtonCotes', 2, len(secTags), *secTags)

Code Developed by: |mhs|
