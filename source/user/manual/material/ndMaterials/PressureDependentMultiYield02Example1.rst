.. _PressureDependentMultiYield02Example1:

Pressure Dependent Multi Yield 02 Example 1
-------------------------------------------

Solid-fluid fully coupled (u-p) plane-strain 9-4 noded element: saturated soil element with pressure dependent material, subjected to 1D sinusoidal base shaking.

The model is a single 9_4_QuadUP element, 2.5 m wide and 2 m high: the 4 corner nodes have 2 displacements and the pore pressure, and the 5 other nodes 2 displacements only. The base is fixed, the pore pressure is zero at the top (drained surface), and the nodes at the same height are tied. Gravity is applied first, with the material elastic and then plastic (**updateMaterialStage**), and then a sinusoidal base acceleration of period 1 s and amplitude 2 m/s\ :sup:`2` is applied for 10 s, followed by 15 s of free vibration. SI units (m, s, kN, ton).

.. tabs::

   .. tab:: Tcl

      .. literalinclude:: PressureDependentMultiYield02Example1.tcl
         :language: none

   .. tab:: Python

      .. literalinclude:: PressureDependentMultiYield02Example1.py
         :language: python

   .. tab:: MATLAB (plotting)

      .. literalinclude:: PressureDependentMultiYield02Example1.m
         :language: matlab

.. note::

   With ``matOpt 2`` the PressureIndependMultiYield material is used instead. In the wiki version of the script the element always used material 1, so this option failed; the element now uses material **$matOpt**.

**Results**

.. figure:: figures/PressureDependMultiYield02/PD02_Ex23Disp.jpg
   :align: center
   :width: 600px
   :figclass: align-center

   Lateral displacement at the element top

.. figure:: figures/PressureDependMultiYield02/PD02_Ex23SS_PQ1.jpg
   :align: center
   :width: 600px
   :figclass: align-center

   Integration point 1: shear stress vs. shear strain, and confinement p vs. deviatoric stress q

.. figure:: figures/PressureDependMultiYield02/PD02_Ex23SS_PQ5.jpg
   :align: center
   :width: 600px
   :figclass: align-center

   Integration point 5: shear stress vs. shear strain, and confinement p vs. deviatoric stress q

.. figure:: figures/PressureDependMultiYield02/PD02_Ex23SS_PQ9.jpg
   :align: center
   :width: 600px
   :figclass: align-center

   Integration point 9: shear stress vs. shear strain, and confinement p vs. deviatoric stress q

.. figure:: figures/PressureDependMultiYield02/PD02_Ex23EPP.jpg
   :align: center
   :width: 600px
   :figclass: align-center

   Excess pore pressure

.. figure:: figures/PressureDependMultiYield02/PD02_Ex23Accel.jpg
   :align: center
   :width: 600px
   :figclass: align-center

   Lateral acceleration at the element top

Example by Jinchi Lu and Zhaohui Yang, UC San Diego, from the OpenSees wiki.
