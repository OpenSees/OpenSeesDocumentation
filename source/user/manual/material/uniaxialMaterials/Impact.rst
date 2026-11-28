.. _Impact:

ImpactMaterial Material
***********************

.. tabs::

   .. tab:: Tcl

      .. function:: uniaxialMaterial ImpactMaterial $matTag $K1 $K2 $deltaY $gap

   .. tab:: Python

      .. code-block:: python

         ops.uniaxialMaterial('ImpactMaterial', matTag, K1, K2, deltaY, gap)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $matTag, |integer|, unique uniaxial material tag
   $K1, |float|, initial stiffness
   $K2, |float|, secondary stiffness
   $deltaY, |float|, "yield displacement (negative)"
   $gap, |float|, "initial gap (negative)"


.. rubric:: Discussion

This command is used to construct an ImpactMaterial material, a compression-only gap material for pounding, e.g. between bridge decks and abutments. It is a bilinear approximation of the Hertz contact model with nonlinear damping proposed by Muthukumar and DesRoches [1]_ [2]_, also used by Nielson [3]_.

The energy dissipated during an impact is

.. math::

   E = \frac{k_h \, \delta_m^{n+1} (1 - e^2)}{n + 1}

where :math:`k_h` is the impact stiffness parameter (typically :math:`EA/L`, or 25,000 k/in\ :sup:`3/2`), :math:`n` is typically 3/2, the exponent of the Hertz power rule, :math:`e` is the coefficient of restitution, typically 0.6 to 0.8, and :math:`\delta_m` is the maximum penetration during the impact. With the effective stiffness :math:`K_{eff} = k_h \sqrt{\delta_m}` and the yield displacement :math:`\delta_y = a \, \delta_m`, where :math:`a` is typically 0.1, the stiffnesses are chosen so that the bilinear model dissipates the same energy as the Hertz model:

.. math::

   K_1 = K_{eff} + \frac{E}{a \, \delta_m^2}, \qquad K_2 = K_{eff} - \frac{E}{(1 - a) \, \delta_m^2}

.. figure:: figures/Impact/ImpactA.gif
   :align: center
   :width: 60%

   Response during an impact

.. figure:: figures/Impact/ImpactB.gif
   :align: center
   :width: 60%

   Response for displacement cycles of increasing amplitude


.. note::

   #. The material is compression-only: **$deltaY** and **$gap** are negative.
   #. **Impact** is another name for this material.

.. admonition:: Example:

   The following example defines an impact material with stiffnesses of **1000.0** and **100.0**, a yield displacement of **-0.01**, and a gap of **-0.02**.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            uniaxialMaterial ImpactMaterial 1 1000.0 100.0 -0.01 -0.02

      .. tab:: Python

         .. code-block:: python

            ops.uniaxialMaterial('ImpactMaterial', 1, 1000.0, 100.0, -0.01, -0.02)

.. [1] Muthukumar, S. and DesRoches, R. "A Hertz Contact Model with Non-linear Damping for Pounding Simulation", Earthquake Engineering and Structural Dynamics, 35, 811-828, 2006.
.. [2] Muthukumar, S. "A Contact Element Approach with Hysteresis Damping for the Analysis and Design of Pounding in Bridges", PhD Thesis, Georgia Institute of Technology, 2003.
.. [3] Nielson, B. "Analytical Fragility Curves for Highway Bridges in Moderate Seismic Zones", PhD Thesis, Georgia Institute of Technology, 2005.

Code Developed by: Mathew Dryden, UC Berkeley
