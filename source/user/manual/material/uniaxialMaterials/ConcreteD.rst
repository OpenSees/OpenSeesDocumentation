.. _ConcreteD:

ConcreteD Material
******************

.. tabs::

   .. tab:: Tcl

      .. function:: uniaxialMaterial ConcreteD $matTag $fc $epsc $ft $epst $Ec $alphac $alphat <$cesp $etap>

   .. tab:: Python

      .. code-block:: python

         ops.uniaxialMaterial('ConcreteD', matTag, fc, epsc, ft, epst, Ec, alphac, alphat, <cesp, etap>)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $matTag, |integer|, unique uniaxial material tag
   $fc, |float|, "concrete compressive strength (negative)"
   $epsc, |float|, "strain at the compressive strength (negative)"
   $ft, |float|, concrete tensile strength
   $epst, |float|, strain at the tensile strength
   $Ec, |float|, initial elastic modulus
   $alphac, |float|, parameter of the descending branch in compression
   $alphat, |float|, parameter of the descending branch in tension
   $cesp, |float|, "plastic parameter, recommended 0.2 to 0.3 (optional: default = 0.25)"
   $etap, |float|, "plastic parameter, recommended 1.0 to 1.3 (optional: default = 1.15)"


.. rubric:: Discussion

This command is used to construct a ConcreteD material, a uniaxial concrete model based on the Chinese code for the design of concrete structures, GB50010-2010 [1]_, with plastic and damage behaviour following the energy-based plastic-damage model of Wu, Li and Faria [2]_, as extended by Ren [3]_ and Zeng [4]_.

.. note::

   #. The compressive strength and the corresponding strain are negative.
   #. The secant moduli, :math:`f_c/\varepsilon_c` and :math:`f_t/\varepsilon_t`, must be smaller than :math:`E_c`.
   #. **$cesp** and **$etap** must be given together.

.. admonition:: Example:

   The following example simulates the compression test of Karsan and Jirsa (1969), in MPa.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            uniaxialMaterial ConcreteD 1 -27.6 -0.002 3.0 0.0001 35000.0 1.0 0.1 0.25 1.15

      .. tab:: Python

         .. code-block:: python

            ops.uniaxialMaterial('ConcreteD', 1, -27.6, -0.002, 3.0, 0.0001, 35000.0, 1.0, 0.1, 0.25, 1.15)

.. [1] Ministry of Housing and Urban-Rural Development of the People's Republic of China. "Code for Design of Concrete Structures", GB50010-2010, Beijing, 2010.
.. [2] Wu, J.Y., Li, J. and Faria, R. "An Energy Release Rate-Based Plastic-Damage Model for Concrete", International Journal of Solids and Structures, 43(3), 583-612, 2006.
.. [3] Ren, X.D. "Multi-Scale Based Stochastic Damage Constitutive Theory for Concrete", Doctoral Dissertation, Tongji University, Shanghai, 2010 (in Chinese).
.. [4] Zeng, S.J. "Dynamic Experimental Research and Stochastic Damage Constitutive Model for Concrete", Doctoral Dissertation, Tongji University, Shanghai, 2012 (in Chinese).

Code Developed by: Zengyong Wan, Decheng Feng, Xiaodan Ren and Jie Li, Tongji University
