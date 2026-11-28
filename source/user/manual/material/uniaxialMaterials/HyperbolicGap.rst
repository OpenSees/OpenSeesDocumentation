.. _HyperbolicGapMaterial:

HyperbolicGapMaterial Material
******************************

.. tabs::

   .. tab:: Tcl

      .. function:: uniaxialMaterial HyperbolicGapMaterial $matTag $Kmax $Kur $Rf $Fult $gap

   .. tab:: Python

      .. code-block:: python

         ops.uniaxialMaterial('HyperbolicGapMaterial', matTag, Kmax, Kur, Rf, Fult, gap)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $matTag, |integer|, unique uniaxial material tag
   $Kmax, |float|, initial stiffness
   $Kur, |float|, unloading and reloading stiffness
   $Rf, |float|, failure ratio
   $Fult, |float|, "ultimate (maximum) passive resistance (negative)"
   $gap, |float|, "initial gap (negative)"


.. rubric:: Discussion

This command is used to construct a HyperbolicGapMaterial material, a compression-only gap material based on the abutment stiffness models for bridges proposed by Wilson and Elgamal [3]_, from large-scale abutment tests on the UCSD outdoor shake table. The model is described for a 1.68 m (5.5 ft) tall backwall and a 1 m wide section of the abutment, to be scaled with the width. The hyperbolic force-displacement relation is based on the work of Duncan and Mokwa [1]_ and Shamsabadi et al. [2]_, with parameters calibrated from the tests; it matches the test data well up to 7.64 cm of longitudinal displacement:

.. math::

   F(x) = \frac{x}{\dfrac{1}{K_{max}} + R_f \dfrac{x}{F_{ult}}}

.. figure:: figures/HyperbolicGap/HyperbolicGapA.png
   :align: center
   :width: 60%

   Hyperbolic force-displacement relation

.. figure:: figures/HyperbolicGap/HyperbolicGapB.png
   :align: center
   :width: 60%

   Cyclic response


.. note::

   #. The material is compression-only: **$Fult** and **$gap** are negative.
   #. Recommended values, per meter of abutment width: :math:`K_{max}` = 20300 kN/m, :math:`K_{ur} = K_{max}`, :math:`R_f` = 0.7, :math:`F_{ult}` = -326 kN, and a gap of -2.54 cm.

.. admonition:: Example:

   The following example defines the material with the recommended values for a 1 m wide abutment, in kN and m units.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            uniaxialMaterial HyperbolicGapMaterial 1 20300.0 20300.0 0.7 -326.0 -0.0254

      .. tab:: Python

         .. code-block:: python

            ops.uniaxialMaterial('HyperbolicGapMaterial', 1, 20300.0, 20300.0, 0.7, -326.0, -0.0254)

.. [1] Duncan, J.M. and Mokwa, R.L. "Passive Earth Pressures: Theories and Tests", Journal of Geotechnical and Geoenvironmental Engineering, ASCE, 127(3), 248-257, 2001.
.. [2] Shamsabadi, A., Rollins, K.M. and Kapuskar, M. "Nonlinear Soil-Abutment-Bridge Structure Interaction for Seismic Performance-Based Design", Journal of Geotechnical and Geoenvironmental Engineering, ASCE, 133(6), 707-720, 2007.
.. [3] Wilson, P. and Elgamal, A. "Large Scale Measurement of Lateral Earth Pressure on Bridge Abutment Back-Wall Subjected to Static and Dynamic Loading", Proceedings of the New Zealand Workshop on Geotechnical Earthquake Engineering, University of Canterbury, Christchurch, 307-315, 2006.

Code Developed by: Mathew Dryden, UC Berkeley, and Patrick Wilson, UCSD
