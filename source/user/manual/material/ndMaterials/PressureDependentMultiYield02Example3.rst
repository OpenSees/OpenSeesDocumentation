.. _PressureDependentMultiYield02Example3:

Pressure Dependent Multi Yield 02 Example 3
-------------------------------------------

Solid-fluid fully coupled (u-p) 20-8 noded brick element: saturated soil element with pressure dependent material, subjected to 1D sinusoidal base shaking.

The model is a single 20_8_BrickUP element, a 1 m cube: the 8 corner nodes have 3 displacements and the pore pressure, and the 12 mid-edge nodes 3 displacements only. The base is fixed, the pore pressure is zero at the top (drained surface), the displacements in the y direction are fixed (a 2D-like column), and the nodes at the same height are tied. Gravity is applied first, with the material elastic and then plastic (**updateMaterialStage**), and then a sinusoidal base acceleration of period 1 s and amplitude 2 m/s\ :sup:`2` is applied for 10 s, followed by 15 s of free vibration. SI units (m, s, kN, ton).

.. tabs::

   .. tab:: Tcl

      .. literalinclude:: PressureDependentMultiYield02Example3.tcl
         :language: none

   .. tab:: Python

      .. literalinclude:: PressureDependentMultiYield02Example3.py
         :language: python

   .. tab:: MATLAB (plotting)

      .. literalinclude:: PressureDependentMultiYield02Example3.m
         :language: matlab

.. note::

   With ``matOpt 2`` the PressureIndependMultiYield material is used instead.

**Results**

.. figure:: figures/PressureDependMultiYield02/PD02_Ex25Disp.jpg
   :align: center
   :width: 600px
   :figclass: align-center

   Lateral displacement at the element top

.. figure:: figures/PressureDependMultiYield02/PD02_Ex25SS_PQ1.jpg
   :align: center
   :width: 600px
   :figclass: align-center

   Integration point 1: shear stress vs. shear strain, and confinement p vs. deviatoric stress q

.. figure:: figures/PressureDependMultiYield02/PD02_Ex25SS_PQ5.jpg
   :align: center
   :width: 600px
   :figclass: align-center

   Integration point 5: shear stress vs. shear strain, and confinement p vs. deviatoric stress q

.. figure:: figures/PressureDependMultiYield02/PD02_Ex25SS_PQ17.jpg
   :align: center
   :width: 600px
   :figclass: align-center

   Integration point 17: shear stress vs. shear strain, and confinement p vs. deviatoric stress q

.. figure:: figures/PressureDependMultiYield02/PD02_Ex25EPP.jpg
   :align: center
   :width: 600px
   :figclass: align-center

   Excess pore pressure

.. figure:: figures/PressureDependMultiYield02/PD02_Ex25Accel.jpg
   :align: center
   :width: 600px
   :figclass: align-center

   Lateral acceleration at the element top

Example by Jinchi Lu and Zhaohui Yang, UC San Diego, from the OpenSees wiki.
