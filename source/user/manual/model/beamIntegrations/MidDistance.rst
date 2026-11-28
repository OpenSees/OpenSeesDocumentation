.. _MidDistance-BeamIntegration:

MidDistance Integration
***********************

.. tabs::

   .. tab:: Tcl

      .. function:: beamIntegration MidDistance $tag $N $secTag1 ... $secTagN $loc1 ... $locN

   .. tab:: Python

      .. code-block:: python

         ops.beamIntegration('MidDistance', tag, N, *secTags, *locs)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $tag, |integer|, unique beam integration tag
   $N, |integer|, number of integration points
   $secTag1 ... $secTagN, |integerList|, "the N section tags, one for each integration point"
   $loc1 ... $locN, |floatList|, "the N locations of the integration points, in natural coordinates, 0 at end I and 1 at end J"


.. rubric:: Discussion

This command is used to construct a MidDistance beamIntegration object, in which the locations of the integration points are given by the user, and each weight is the distance between the midpoints to the adjacent points:

.. math::

   w_1 = \frac{x_1 + x_2}{2}, \quad w_i = \frac{x_{i+1} - x_{i-1}}{2} \;\; (i = 2, \ldots, N-1), \quad w_N = 1 - \frac{x_{N-1} + x_N}{2}

The weights are always positive and sum to 1, so the rule is exact for constant functions only.

.. note::

   #. The points should be given in increasing order of location.

.. admonition:: Example:

   The following example creates a MidDistance integration with **5** points at **0.0, 0.2, 0.5, 0.8** and **1.0**. The weights are **0.1, 0.25, 0.3, 0.25** and **0.1**.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            beamIntegration MidDistance 1 5 1 2 2 2 1  0.0 0.2 0.5 0.8 1.0

      .. tab:: Python

         .. code-block:: python

            secTags = [1, 2, 2, 2, 1]
            locs = [0.0, 0.2, 0.5, 0.8, 1.0]
            ops.beamIntegration('MidDistance', 1, len(secTags), *secTags, *locs)

Code Developed by: |mhs|
