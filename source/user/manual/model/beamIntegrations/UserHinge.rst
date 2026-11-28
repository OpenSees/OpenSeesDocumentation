.. _UserHinge-BeamIntegration:

UserHinge Integration
*********************

.. tabs::

   .. tab:: Tcl

      .. function:: beamIntegration UserHinge $tag $secTagE $npI $secTagI1 ... $locI1 ... $wtI1 ... $npJ $secTagJ1 ... $locJ1 ... $wtJ1 ...

   .. tab:: Python

      .. code-block:: python

         ops.beamIntegration('UserHinge', tag, secTagE, npI, *secTagsI, *locsI, *wtsI, npJ, *secTagsJ, *locsJ, *wtsJ)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $tag, |integer|, unique beam integration tag
   $secTagE, |integer|, "tag of the section of the element interior"
   $npI, |integer|, number of integration points in the hinge at end I
   $secTagI1 ..., |integerList|, "the npI section tags of the points in the hinge at end I"
   $locI1 ..., |floatList|, "the npI locations of the points in the hinge at end I, in natural coordinates (0 at end I)"
   $wtI1 ..., |floatList|, "the npI weights of the points in the hinge at end I"
   $npJ, |integer|, number of integration points in the hinge at end J
   $secTagJ1 ..., |integerList|, "the npJ section tags of the points in the hinge at end J"
   $locJ1 ..., |floatList|, "the npJ locations of the points in the hinge at end J, in natural coordinates (1 at end J)"
   $wtJ1 ..., |floatList|, "the npJ weights of the points in the hinge at end J"


.. rubric:: Discussion

This command is used to construct a UserHinge beamIntegration object, a plastic hinge integration in which the integration points and weights in each hinge region are given by the user. The hinge regions extend from each end of the element over the sum of the weights of their points. The element interior uses the section **$secTagE**, integrated with two-point Gauss-Legendre integration.

.. note::

   #. For each hinge, the section tags, then the locations, then the weights are given, each a list of np values.
   #. The weights of a hinge sum to its length, as a fraction of the element length.

.. admonition:: Example:

   The following example creates a UserHinge integration with two points in each hinge, using sections **1** and **2** at end I and **2** and **1** at end J, each hinge with a length of **0.1** of the element length, and elastic section **5** in the interior.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            beamIntegration UserHinge 1 5  2 1 2 0.0 0.1 0.05 0.05  2 2 1 0.9 1.0 0.05 0.05

      .. tab:: Python

         .. code-block:: python

            secE = 5
            secsI = [1, 2]; locsI = [0.0, 0.1]; wtsI = [0.05, 0.05]
            secsJ = [2, 1]; locsJ = [0.9, 1.0]; wtsJ = [0.05, 0.05]
            ops.beamIntegration('UserHinge', 1, secE, len(secsI), *secsI, *locsI, *wtsI,
                                len(secsJ), *secsJ, *locsJ, *wtsJ)

Code Developed by: |mhs|
