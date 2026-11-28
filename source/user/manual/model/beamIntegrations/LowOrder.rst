.. _LowOrder-BeamIntegration:

LowOrder Integration
********************

.. tabs::

   .. tab:: Tcl

      .. function:: beamIntegration LowOrder $tag $N $secTag1 ... $secTagN $loc1 ... $locN <$wt1 ... $wtNc>

   .. tab:: Python

      .. code-block:: python

         ops.beamIntegration('LowOrder', tag, N, *secTags, *locs, *wts)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $tag, |integer|, unique beam integration tag
   $N, |integer|, number of integration points
   $secTag1 ... $secTagN, |integerList|, "the N section tags, one for each integration point"
   $loc1 ... $locN, |floatList|, "the N locations of the integration points, in natural coordinates, 0 at end I and 1 at end J"
   $wt1 ... $wtNc, |floatList|, "the weights of the first Nc integration points, 0 <= Nc <= N (optional: Nc is the number of weights given)"


.. rubric:: Discussion

This command is used to construct a LowOrder beamIntegration object [1]_. It is a generalization of the :ref:`FixedLocation <FixedLocation-BeamIntegration>` and :ref:`UserDefined <UserDefined-BeamIntegration>` approaches, and is useful for moving load analysis. The locations of all the integration points are given, the weights of the first :math:`N_c` points are given, and the remaining :math:`N_f = N - N_c` weights are computed by the method of undetermined coefficients:

.. math::

   \sum_{i=1}^{N_f} x_{fi}^{j-1} w_{fi} = \frac{1}{j} - \sum_{i=1}^{N_c} x_{ci}^{j-1} w_{ci}, \qquad j = 1, \ldots, N_f

The rule is exact for polynomials of degree :math:`N - N_c - 1`.

.. note::

   #. :math:`N_c` is the number of weights given. With no weights, :ref:`FixedLocation <FixedLocation-BeamIntegration>` integration is recovered, and with :math:`N` weights, :ref:`UserDefined <UserDefined-BeamIntegration>` integration.
   #. The given weights are assigned to the first :math:`N_c` points, so list the points with known weights first.

.. admonition:: Example:

   The following example creates a LowOrder integration with **5** points, with weights of **0.1** given at the two end points (listed first), and the weights of the three interior points computed.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            beamIntegration LowOrder 1 5 1 1 2 2 2  0.0 1.0 0.2 0.5 0.8  0.1 0.1

      .. tab:: Python

         .. code-block:: python

            secTags = [1, 1, 2, 2, 2]
            locs = [0.0, 1.0, 0.2, 0.5, 0.8]
            wts = [0.1, 0.1]
            ops.beamIntegration('LowOrder', 1, len(secTags), *secTags, *locs, *wts)

.. [1] Kidarsa, A., Scott, M.H. and Higgins, C.C. "Analysis of Moving Loads Using Force-Based Finite Elements", Finite Elements in Analysis and Design, 44(4), 214-224, 2008.

Code Developed by: |mhs|
