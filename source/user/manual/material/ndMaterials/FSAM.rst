.. _FSAM:

FSAM Material
*************

.. tabs::

   .. tab:: Tcl

      .. function:: nDMaterial FSAM $matTag $rho $sXTag $sYTag $concTag $rouX $rouY $nu $alfadow

   .. tab:: Python

      .. code-block:: python

         ops.nDMaterial('FSAM', matTag, rho, sXTag, sYTag, concTag, rouX, rouY, nu, alfadow)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $matTag, |integer|, unique nD material tag
   $rho, |float|, mass density
   $sXTag, |integer|, "tag of the uniaxial steel material for the reinforcement in the x (horizontal) direction"
   $sYTag, |integer|, "tag of the uniaxial steel material for the reinforcement in the y (vertical) direction"
   $concTag, |integer|, "tag of the uniaxial concrete material, to be defined with :ref:`ConcreteCM <ConcreteCM>`"
   $rouX, |float|, "reinforcing ratio in the x direction, As,x / Agross,x"
   $rouY, |float|, "reinforcing ratio in the y direction, As,y / Agross,y"
   $nu, |float|, "friction coefficient of the concrete, 0.0 < nu < 1.5"
   $alfadow, |float|, "stiffness coefficient of the dowel action of the reinforcement, 0.0 < alfadow < 0.05"


.. rubric:: Discussion

This command is used to construct an FSAM material, the Fixed-Strut-Angle Model [1]_, a plane stress model of reinforced concrete panels under in-plane reversed cyclic loading. Perfect bond is assumed between the concrete and the reinforcement. The concrete stress-strain relationship is uniaxial, along the struts, but includes biaxial softening in compression and damage. The shear transfer across cracks is represented by an elasto-plastic, friction-based aggregate interlock model, and the dowel action of the reinforcement by a linear-elastic model. The material is intended for the SFI_MVLEM element, but can be used with other plane stress elements.

.. admonition:: Example:

   The following example defines an FSAM material for a wall panel, with steel materials **1** and **2** and the ConcreteCM material **3**.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            nDMaterial FSAM 4 0.0 1 2 3 0.0027 0.0027 0.2 0.012

      .. tab:: Python

         .. code-block:: python

            ops.nDMaterial('FSAM', 4, 0.0, 1, 2, 3, 0.0027, 0.0027, 0.2, 0.012)

.. [1] Kolozvari, K., Orakcal, K. and Wallace, J.W. "Shear-Flexure Interaction Modeling of Reinforced Concrete Structural Walls and Columns under Reversed Cyclic Loading", PEER Report 2015/12, University of California, Berkeley, 2015.

Code Developed by: Kristijan Kolozvari, California State University, Fullerton
