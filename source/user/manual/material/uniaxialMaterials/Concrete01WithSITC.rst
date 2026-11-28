.. _Concrete01WithSITC:

Concrete01WithSITC Material
***************************

.. tabs::

   .. tab:: Tcl

      .. function:: uniaxialMaterial Concrete01WithSITC $matTag $fpc $epsc0 $fpcu $epsU <$endStrainSITC>

   .. tab:: Python

      .. code-block:: python

         ops.uniaxialMaterial('Concrete01WithSITC', matTag, fpc, epsc0, fpcu, epsU, <endStrainSITC>)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $matTag, |integer|, unique uniaxial material tag
   $fpc, |float|, "concrete compressive strength at 28 days (negative)"
   $epsc0, |float|, "strain at the maximum strength (negative)"
   $fpcu, |float|, "crushing strength (negative)"
   $epsU, |float|, "strain at the crushing strength (negative)"
   $endStrainSITC, |float|, "strain at the end of the stuff-in-the-cracks effect (optional: default = 0.03)"


.. rubric:: Discussion

This command is used to construct a Concrete01WithSITC material, a modification of :ref:`Concrete01 <Concrete01>`, the Kent-Scott-Park concrete model with degraded linear unloading and reloading stiffness (Karsan and Jirsa) and no tensile strength. The modification represents the effect of "stuff in the cracks" (SITC), i.e. debris in the cracks that causes the cracks to close, and compressive stress to develop, before the strain returns to zero, as proposed by Stanton and McNiven [1]_.

.. note::

   #. The compressive parameters are negative.
   #. The initial slope of the model is :math:`2 f_{pc} / \varepsilon_{c0}`.

.. admonition:: Example:

   The following example defines a Concrete01WithSITC material in ksi units.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            uniaxialMaterial Concrete01WithSITC 1 -4.0 -0.002 -0.8 -0.006

      .. tab:: Python

         .. code-block:: python

            ops.uniaxialMaterial('Concrete01WithSITC', 1, -4.0, -0.002, -0.8, -0.006)

.. [1] Stanton, J.F. and McNiven, H.D. "The Development of a Mathematical Model to Predict the Flexural Response of Reinforced Concrete Beams to Cyclic Loads, Using System Identification", Report EERC 79/02, University of California, Berkeley, 1979.

Code Developed by: Won Lee, Stanford University
