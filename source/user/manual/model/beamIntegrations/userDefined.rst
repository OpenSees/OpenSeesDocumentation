.. _UserDefined-BeamIntegration:

UserDefined Integration
***********************

.. tabs::

   .. tab:: Tcl

      .. function:: beamIntegration UserDefined $tag $N $secTag1 ... $secTagN $loc1 ... $locN $wt1 ... $wtN

   .. tab:: Python

      .. code-block:: python

         ops.beamIntegration('UserDefined', tag, N, *secTags, *locs, *wts)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $tag, |integer|, unique beam integration tag
   $N, |integer|, number of integration points
   $secTag1 ... $secTagN, |integerList|, "the N section tags, one for each integration point"
   $loc1 ... $locN, |floatList|, "the N locations of the integration points, in natural coordinates, 0 at end I and 1 at end J"
   $wt1 ... $wtN, |floatList|, "the N weights of the integration points, on the domain [0, 1], i.e. they should sum to 1"


.. rubric:: Discussion

This command is used to construct a UserDefined beamIntegration object, in which both the locations and the weights of the integration points are given by the user. In general the rule has no particular order of accuracy; it is exact for constant functions if the weights sum to 1.

.. note::

   #. The section tags, then the locations, then the weights are given, each a list of N values.

.. admonition:: Example:

   The following example creates a UserDefined integration with **5** points, using section **1** at the outer points and section **2** at the interior ones.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            beamIntegration UserDefined 1 5 1 2 2 2 1  0.1 0.3 0.5 0.7 0.9  0.2 0.15 0.3 0.15 0.2

      .. tab:: Python

         .. code-block:: python

            secTags = [1, 2, 2, 2, 1]
            locs = [0.1, 0.3, 0.5, 0.7, 0.9]
            wts = [0.2, 0.15, 0.3, 0.15, 0.2]
            ops.beamIntegration('UserDefined', 1, len(secTags), *secTags, *locs, *wts)

Code Developed by: |mhs|
