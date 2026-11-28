.. _PressureIndependentMultiYieldExample2:

Pressure Independent Multi Yield Example 2
------------------------------------------

Elastic Pressure Independent Wet Level Pushover: a single 2D plane-strain quadrilateral element, subjected to a monotonic pushover.

The element is a 1 m square of soil, with its base nodes fixed and its top nodes tied together. Gravity is applied first, in a static analysis, and then a horizontal load at the top node 3, increasing linearly with time (1 kN per second), is applied for 20 s. The material stays in its elastic stage (**updateMaterialStage** stage 0) during the whole analysis, so the response is linear. SI units (m, s, kN, ton).

.. tabs::

   .. tab:: Tcl

      .. literalinclude:: PressureIndependentMultiYieldExample2.tcl
         :language: none

   .. tab:: Python

      .. literalinclude:: PressureIndependentMultiYieldExample2.py
         :language: python

   .. tab:: MATLAB (plotting)

      .. literalinclude:: PressureIndependentMultiYieldExample2.m
         :language: matlab

.. note::

   The FluidSolidPorous material (tag 1) is defined but not used: the element uses the PressureIndependMultiYield material (tag 2) directly. To include the pore fluid in the undrained response, use material 1 in the element.

**Results**

.. figure:: figures/PressureIndependMultiYield/PInd_Ex2Disp.png
   :align: center
   :width: 450px
   :figclass: align-center

   Lateral displacement at the element top

.. figure:: figures/PressureIndependMultiYield/PInd_Ex2SS_PQ1.png
   :align: center
   :width: 450px
   :figclass: align-center

   Integration point 1: shear stress vs. shear strain, and confinement p vs. deviatoric stress q

.. figure:: figures/PressureIndependMultiYield/PInd_Ex2SS_PQ3.png
   :align: center
   :width: 450px
   :figclass: align-center

   Integration point 3: shear stress vs. shear strain, and confinement p vs. deviatoric stress q

Example by Zhaohui Yang, UC San Diego, from the OpenSees wiki.
