.. _PressureIndependentMultiYieldExample1:

Pressure Independent Multi Yield Example 1
------------------------------------------

Elastic Pressure Independent Wet Level Dynamic: a single 2D plane-strain quadrilateral element, subjected to sinusoidal base shaking.

The element is a 1 m square of soil, with its base nodes fixed and its top nodes tied together. Gravity is applied first, in a static analysis, and then a sinusoidal base acceleration of period 1 s and amplitude 9.81 m/s\ :sup:`2` is applied for 10 s, followed by 10 s of free vibration. The material stays in its elastic stage (**updateMaterialStage** stage 0) during the whole analysis, so the response is linear. SI units (m, s, kN, ton).

.. tabs::

   .. tab:: Tcl

      .. literalinclude:: PressureIndependentMultiYieldExample1.tcl
         :language: none

   .. tab:: Python

      .. literalinclude:: PressureIndependentMultiYieldExample1.py
         :language: python

   .. tab:: MATLAB (plotting)

      .. literalinclude:: PressureIndependentMultiYieldExample1.m
         :language: matlab

.. note::

   The FluidSolidPorous material (tag 1) is defined but not used: the element uses the PressureIndependMultiYield material (tag 2) directly. To include the pore fluid in the undrained response, use material 1 in the element.

**Results**

.. figure:: figures/PressureIndependMultiYield/PInd_Ex1Disp.png
   :align: center
   :width: 450px
   :figclass: align-center

   Lateral displacement at the element top

.. figure:: figures/PressureIndependMultiYield/PInd_Ex1Accel.png
   :align: center
   :width: 450px
   :figclass: align-center

   Lateral acceleration at the element top

.. figure:: figures/PressureIndependMultiYield/PInd_Ex1SSIP1.png
   :align: center
   :width: 700px
   :figclass: align-center

   Integration point 1: shear stress vs. shear strain, and confinement p vs. deviatoric stress q

.. figure:: figures/PressureIndependMultiYield/PInd_Ex1SSIP3.png
   :align: center
   :width: 700px
   :figclass: align-center

   Integration point 3: shear stress vs. shear strain, and confinement p vs. deviatoric stress q

Example by Zhaohui Yang, UC San Diego, from the OpenSees wiki.
