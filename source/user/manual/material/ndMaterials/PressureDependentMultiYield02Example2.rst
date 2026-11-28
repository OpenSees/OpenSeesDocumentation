.. _PressureDependentMultiYield02Example2:

Pressure Dependent Multi Yield 02 Example 2
-------------------------------------------

Solid-fluid fully coupled (u-p) 8-node brick element: saturated soil element with pressure dependent material, subjected to 1D sinusoidal base shaking.

The model is a single brickUP element, a 1 m cube: all nodes have 3 displacements and the pore pressure. The base is fixed, the pore pressure is zero at the top (drained surface), the displacements in the y direction are fixed (a 2D-like column), and the top nodes are tied. Gravity is applied first, with the material elastic and then plastic (**updateMaterialStage**), and then a sinusoidal base acceleration of period 1 s and amplitude 1 m/s\ :sup:`2` is applied for 10 s, followed by 15 s of free vibration. SI units (m, s, kN, ton).

.. tabs::

   .. tab:: Tcl

      .. literalinclude:: PressureDependentMultiYield02Example2.tcl
         :language: none

   .. tab:: Python

      .. literalinclude:: PressureDependentMultiYield02Example2.py
         :language: python

   .. tab:: MATLAB (plotting)

      .. literalinclude:: PressureDependentMultiYield02Example2.m
         :language: matlab

**Results**

.. figure:: figures/PressureDependMultiYield02/PD02_Ex24Disp.jpg
   :align: center
   :width: 600px
   :figclass: align-center

   Lateral displacement at the element top

.. figure:: figures/PressureDependMultiYield02/PD02_Ex24SS_PQ1.jpg
   :align: center
   :width: 600px
   :figclass: align-center

   Integration point 1: shear stress vs. shear strain, and confinement p vs. deviatoric stress q

.. figure:: figures/PressureDependMultiYield02/PD02_Ex24SS_PQ3.jpg
   :align: center
   :width: 600px
   :figclass: align-center

   Integration point 3: shear stress vs. shear strain, and confinement p vs. deviatoric stress q

.. figure:: figures/PressureDependMultiYield02/PD02_Ex24SS_PQ5.jpg
   :align: center
   :width: 600px
   :figclass: align-center

   Integration point 5: shear stress vs. shear strain, and confinement p vs. deviatoric stress q

.. figure:: figures/PressureDependMultiYield02/PD02_Ex24EPP.jpg
   :align: center
   :width: 600px
   :figclass: align-center

   Excess pore pressure

.. figure:: figures/PressureDependMultiYield02/PD02_Ex24Accel.jpg
   :align: center
   :width: 600px
   :figclass: align-center

   Lateral acceleration at the element top

Example by Jinchi Lu and Zhaohui Yang, UC San Diego, from the OpenSees wiki.
