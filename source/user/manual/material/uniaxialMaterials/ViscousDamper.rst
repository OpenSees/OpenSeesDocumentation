.. _ViscousDamper:

ViscousDamper Material
**********************

.. tabs::

   .. tab:: Tcl

      .. function:: uniaxialMaterial ViscousDamper $matTag $K $Cd $alpha <$LGap> <$NM $RelTol $AbsTol $MaxHalf>

   .. tab:: Python

      .. code-block:: python

         ops.uniaxialMaterial('ViscousDamper', matTag, K, Cd, alpha, LGap, NM, RelTol, AbsTol, MaxHalf)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $matTag, |integer|, unique uniaxial material tag
   $K, |float|, "elastic stiffness of the linear spring, representing the axial flexibility of the device, e.g. of the brace and the damper"
   $Cd, |float|, damping coefficient
   $alpha, |float|, velocity exponent
   $LGap, |float|, "gap length, e.g. to simulate the tolerance of the pins (optional: default = 0.0)"
   $NM, |integer|, "adaptive integration method: 1 Dormand-Prince 5(4), 2 6th order Adams-Bashforth-Moulton, 3 modified Rosenbrock triple (optional: default = 1)"
   $RelTol, |float|, "relative error tolerance of the integration (optional: default = 1.0e-6)"
   $AbsTol, |float|, "absolute error tolerance of the integration (optional: default = 1.0e-10)"
   $MaxHalf, |integer|, "maximum number of sub-step halvings in a step (optional: default = 15)"


.. rubric:: Discussion

This command is used to construct a ViscousDamper material, which simulates the hysteretic response of a nonlinear viscous damper with a Maxwell model: a linear spring of stiffness :math:`K` in series with a nonlinear dashpot, whose force is

.. math::

   F = C_d \, \text{sgn}(\dot u_d) \, |\dot u_d|^{\alpha}

where :math:`\dot u_d` is the velocity of the dashpot. The constitutive equations are solved with an adaptive numerical algorithm [1]_ [2]_.

.. figure:: figures/ViscousDamper/Fig2_ViscousDampers.png
   :align: center
   :width: 60%

   Response of the ViscousDamper material for various input parameters

.. note::

   #. The optional arguments can be given as: none; **$LGap** only; or all of **$LGap $NM $RelTol $AbsTol $MaxHalf**.
   #. The units of **$Cd** depend on **$alpha**, e.g. kN(s/mm)^0.3 for kN, mm and :math:`\alpha = 0.3`.

.. admonition:: Example:

   The following example defines a ViscousDamper material, in kN and mm units, with a stiffness of **300.0** kN/mm, a damping coefficient of **280.3** kN(s/mm)^0.3, and a velocity exponent of **0.3**, first with the default integration options, then with them given explicitly.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            uniaxialMaterial ViscousDamper 1 300.0 280.3 0.3
            uniaxialMaterial ViscousDamper 2 300.0 280.3 0.3 0.0 1 1.0e-6 1.0e-10 15

      .. tab:: Python

         .. code-block:: python

            ops.uniaxialMaterial('ViscousDamper', 1, 300.0, 280.3, 0.3)
            ops.uniaxialMaterial('ViscousDamper', 2, 300.0, 280.3, 0.3, 0.0, 1, 1.0e-6, 1.0e-10, 15)

.. [1] Akcelyan, S., Lignos, D.G. and Hikino, T. "Adaptive Numerical Method Algorithms for Nonlinear Viscous and Bilinear Oil Damper Models Subjected to Dynamic Loading", Soil Dynamics and Earthquake Engineering, 113, 488-502, 2018.
.. [2] Akcelyan, S., Lignos, D.G., Hikino, T. and Nakashima, M. "Evaluation of Simplified and State-of-the-Art Analysis Procedures for Steel Frame Buildings Equipped with Supplemental Damping Devices Based on E-Defense Full-Scale Shake Table Tests", Journal of Structural Engineering, ASCE, 142(6), 04016024, 2016.

Code Developed by: Sarven Akcelyan and Dimitrios G. Lignos, McGill University
