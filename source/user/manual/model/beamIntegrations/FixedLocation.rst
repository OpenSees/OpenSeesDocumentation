.. _FixedLocation-BeamIntegration:

FixedLocation Integration
*************************

.. tabs::

   .. tab:: Tcl

      .. function:: beamIntegration FixedLocation $tag $N $secTag1 ... $secTagN $loc1 ... $locN

   .. tab:: Python

      .. code-block:: python

         ops.beamIntegration('FixedLocation', tag, N, *secTags, *locs)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $tag, |integer|, unique beam integration tag
   $N, |integer|, number of integration points
   $secTag1 ... $secTagN, |integerList|, "the N section tags, one for each integration point"
   $loc1 ... $locN, |floatList|, "the N locations of the integration points, in natural coordinates, 0 at end I and 1 at end J"


.. rubric:: Discussion

This command is used to construct a FixedLocation beamIntegration object, in which the locations of the integration points are given by the user, and the weights are computed by the method of undetermined coefficients, i.e. by solving the Vandermonde system

.. math::

   \sum_{i=1}^{N} x_i^{j-1} w_i = \int_0^1 x^{j-1} dx = \frac{1}{j}, \qquad j = 1, \ldots, N

so the rule is exact for polynomials of degree :math:`N-1`. :ref:`NewtonCotes <NewtonCotes-BeamIntegration>` integration is recovered when the points are equally spaced.

.. note::

   #. The integration points can be placed at locations of interest, e.g. under concentrated loads, or at changes in section.
   #. For some locations, the computed weights can be negative, which is not desirable in nonlinear analysis. Check the weights, e.g. with :ref:`MidDistance <MidDistance-BeamIntegration>` as an alternative.

.. admonition:: Example:

   The following example creates a FixedLocation integration with **5** points at **0.0, 0.2, 0.5, 0.8** and **1.0**, using section **1** at the ends and section **2** at the interior points.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            beamIntegration FixedLocation 1 5 1 2 2 2 1  0.0 0.2 0.5 0.8 1.0

      .. tab:: Python

         .. code-block:: python

            secTags = [1, 2, 2, 2, 1]
            locs = [0.0, 0.2, 0.5, 0.8, 1.0]
            ops.beamIntegration('FixedLocation', 1, len(secTags), *secTags, *locs)

Code Developed by: |mhs|
