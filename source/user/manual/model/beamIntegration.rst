.. _beamIntegration:

beamIntegration Command
***********************

.. tabs::

   .. tab:: Tcl

      .. function:: beamIntegration $integrationType $tag $arg1 ...

   .. tab:: Python

      .. code-block:: python

         ops.beamIntegration(integrationType, tag, *args)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $integrationType, |string|, the integration type
   $tag, |integer|, unique beam integration tag
   $arg1 ..., |list|, "arguments that depend on the type: usually the section tag(s), and the number of integration points or the hinge lengths"

The following subsections contain information about each integration type and its arguments:

**Distributed Plasticity:**

.. toctree::
   :maxdepth: 1

   beamIntegrations/Lobatto
   beamIntegrations/Legendre
   beamIntegrations/NewtonCotes
   beamIntegrations/Radau
   beamIntegrations/Trapezoidal
   beamIntegrations/CompositeSimpson
   beamIntegrations/userDefined
   beamIntegrations/FixedLocation
   beamIntegrations/LowOrder
   beamIntegrations/MidDistance

**Plastic Hinge:**

.. toctree::
   :maxdepth: 1

   beamIntegrations/ConcentratedPlasticity
   beamIntegrations/ConcentratedCurvature
   beamIntegrations/UserHinge
   beamIntegrations/HingeMidpoint
   beamIntegrations/HingeRadau
   beamIntegrations/HingeRadauTwo
   beamIntegrations/HingeEndpoint
   beamIntegrations/RegularizedHinge


.. rubric:: Discussion

This command is used to construct a BeamIntegration object, which defines the integration points along a beam-column element: their locations, their weights, and the section at each point. It is used by the :ref:`forceBeamColumn`, :ref:`dispBeamColumn` and other beam-column elements, which take the beam integration tag as an argument. The same beamIntegration can be used by any number of elements.

The element response is computed by integrating the section response along the element length :math:`L`:

.. math::

   \int_0^L f(x) \, dx \approx L \sum_{i=1}^{N} w_i f(\xi_i L)

where :math:`\xi_i` are the locations of the :math:`N` integration points, in natural coordinates :math:`0 \le \xi \le 1`, and :math:`w_i` their weights. Two families of integration are available:

* **Distributed plasticity:** a section is placed at every integration point, and yielding can occur at any of them. The quadrature rule determines the locations and the weights. Gauss-Lobatto is the usual choice for :ref:`forceBeamColumn` elements, as it places points at the element ends, where the moments are largest.
* **Plastic hinge:** yielding is confined to regions of specified length :math:`l_p` at the element ends, each represented by a hinge section, while the interior of the element uses a second, usually elastic, section. A summary of these methods is given in [ScottFenves2006]_.

.. csv-table:: Distributed Plasticity Integration
   :header: "Type", "Points and weights"
   :widths: 25, 60

   :doc:`Lobatto <beamIntegrations/Lobatto>`, "Gauss-Lobatto: points at both ends; exact for polynomials of degree 2N-3"
   :doc:`Legendre <beamIntegrations/Legendre>`, "Gauss-Legendre: interior points only; exact for degree 2N-1"
   :doc:`NewtonCotes <beamIntegrations/NewtonCotes>`, "equally spaced points, including both ends"
   :doc:`Radau <beamIntegrations/Radau>`, "Gauss-Radau: a point at one end (I) only"
   :doc:`Trapezoidal <beamIntegrations/Trapezoidal>`, "trapezoidal rule, equally spaced points"
   :doc:`CompositeSimpson <beamIntegrations/CompositeSimpson>`, "composite Simpson rule, odd number of equally spaced points (also Simpson)"
   :doc:`UserDefined <beamIntegrations/userDefined>`, "locations and weights given by the user"
   :doc:`FixedLocation <beamIntegrations/FixedLocation>`, "locations given by the user; weights computed for polynomial accuracy"
   :doc:`LowOrder <beamIntegrations/LowOrder>`, "locations given by the user, some weights given and the rest computed"
   :doc:`MidDistance <beamIntegrations/MidDistance>`, "locations given by the user; weights from the midpoints between adjacent points"

.. csv-table:: Plastic Hinge Integration
   :header: "Type", "Hinge representation"
   :widths: 25, 60

   :doc:`ConcentratedPlasticity <beamIntegrations/ConcentratedPlasticity>`, "one plastic-rotation point at each end, and three elastic-curvature points along the length"
   :doc:`ConcentratedCurvature <beamIntegrations/ConcentratedCurvature>`, "one point at each end representing the plastic hinge, and three elastic-curvature points along the elastic segment"
   :doc:`UserHinge <beamIntegrations/UserHinge>`, "user-defined points and weights in the hinge regions"
   :doc:`HingeMidpoint <beamIntegrations/HingeMidpoint>`, "midpoint rule in each hinge region"
   :doc:`HingeRadau <beamIntegrations/HingeRadau>`, "modified two-point Gauss-Radau: hinge points at the element ends, exact for linear curvature"
   :doc:`HingeRadauTwo <beamIntegrations/HingeRadauTwo>`, "two-point Gauss-Radau in each hinge region"
   :doc:`HingeEndpoint <beamIntegrations/HingeEndpoint>`, "endpoint rule in each hinge region"
   :doc:`RegularizedHinge <beamIntegrations/RegularizedHinge>`, "regularizes a distributed plasticity integration so softening localizes over a specified hinge length"

.. note::

   #. **Non-prismatic members:** for the Lobatto, Legendre, NewtonCotes, Radau, Trapezoidal and CompositeSimpson types, instead of one section tag and the number of points, :math:`N`, the number of points can be given followed by :math:`N` section tags, one for each point from end I to end J:

      .. code-block:: tcl

         beamIntegration Lobatto $tag $secTag $N                     ;# same section at all N points
         beamIntegration Lobatto $tag $N $secTag1 $secTag2 ... $secTagN

      This allows the cross-section or reinforcement to vary along the element.
   #. The number of integration points affects the accuracy of a force-based element, but, with distributed plasticity, more points also mean the plastic deformations localize over a shorter length when the section softens. See [ColemanSpacone2001]_.
   #. The beamIntegration must be defined before the elements that use it, and the sections it refers to before the elements are created.

.. admonition:: Example

   The following example defines a five-point Gauss-Lobatto integration with section **1** at every point, a three-point Lobatto integration with sections **1**, **2** and **3** for a tapered member, and a HingeRadau integration with hinge section **1** and hinge length **10.0** at each end, and elastic section **2** in the interior. The first is then used by a force-based element.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            beamIntegration Lobatto 1 1 5
            beamIntegration Lobatto 2 3 1 2 3
            beamIntegration HingeRadau 3 1 10.0 1 10.0 2

            element forceBeamColumn 1 1 2 1 1

      .. tab:: Python

         .. code-block:: python

            ops.beamIntegration('Lobatto', 1, 1, 5)
            ops.beamIntegration('Lobatto', 2, 3, 1, 2, 3)
            ops.beamIntegration('HingeRadau', 3, 1, 10.0, 1, 10.0, 2)

            ops.element('forceBeamColumn', 1, 1, 2, 1, 1)

.. [ScottFenves2006] Scott, M.H. and Fenves, G.L. "Plastic Hinge Integration Methods for Force-Based Beam-Column Elements", Journal of Structural Engineering, ASCE, 132(2), 244-252, 2006.

.. [ColemanSpacone2001] Coleman, J. and Spacone, E. "Localization Issues in Force-Based Frame Elements", Journal of Structural Engineering, ASCE, 127(11), 1257-1265, 2001.

Code Developed by: |mhs|
