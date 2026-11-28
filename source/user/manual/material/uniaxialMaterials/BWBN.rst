.. _BWBN:

BWBN Material
*************

.. tabs::

   .. tab:: Tcl

      .. function:: uniaxialMaterial BWBN $matTag $alpha $ko $n $gamma $beta $Ao $q $zetas $p $Shi $deltaShi $lambda $tol $maxIter

   .. tab:: Python

      .. code-block:: python

         ops.uniaxialMaterial('BWBN', matTag, alpha, ko, n, gamma, beta, Ao, q, zetas, p, Shi, deltaShi, lambda, tol, maxIter)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $matTag, |integer|, unique uniaxial material tag
   $alpha, |float|, "ratio of the post-yield to the initial stiffness, 0 < alpha < 1"
   $ko, |float|, initial elastic stiffness
   $n, |float|, "parameter controlling the transition from linear to nonlinear response; the larger, the sharper (usually n >= 1)"
   $gamma $beta, |float|, "parameters controlling the shape of the hysteresis loop: softening, hardening or quasi-linear response (see :ref:`BoucWen <BoucWen>`)"
   $Ao, |float|, parameter controlling the tangent stiffness
   $q $zetas $p $Shi $deltaShi $lambda, |float|, parameters controlling the pinching
   $tol, |float|, tolerance of the iterations
   $maxIter, |integer|, maximum number of iterations


.. rubric:: Discussion

This command is used to construct a BWBN material, a Bouc-Wen model extended to include pinching, after Baber and Noori [1]_ and Foliente [2]_. It has been used to model yielding shear panel devices (YSPD) [3]_ [4]_.

.. figure:: figures/BWBN/BWBN_YSPD.jpg
   :align: center
   :width: 60%

   Cyclic force-displacement response of yielding shear panel devices modeled with the BWBN material


.. note::

   #. For the parameters that control the shape of the loop, see the notes of the :ref:`BoucWen <BoucWen>` material.

.. admonition:: Example:

   The following example defines a BWBN material with an initial stiffness of **100.0** and a post-yield stiffness ratio of **0.05**.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            uniaxialMaterial BWBN 1 0.05 100.0 2.0 0.5 0.5 1.0 0.1 0.9 1.0 0.1 0.01 0.5 1.0e-8 20

      .. tab:: Python

         .. code-block:: python

            ops.uniaxialMaterial('BWBN', 1, 0.05, 100.0, 2.0, 0.5, 0.5, 1.0, 0.1, 0.9, 1.0, 0.1, 0.01, 0.5, 1.0e-8, 20)

.. [1] Baber, T.T. and Noori, M.N. "Modeling General Hysteresis Behavior and Random Vibration Application", Journal of Vibration, Acoustics, Stress and Reliability in Design, 108, 411-420, 1986.
.. [2] Foliente, G.C. "Hysteresis Modeling of Wood Joints and Structural Systems", Journal of Structural Engineering, ASCE, 121(6), 1013-1022, 1995.
.. [3] Hossain, M.R. and Ashraf, M. "Mathematical Modelling of Yielding Shear Panel Device", Thin-Walled Structures, 59, 153-161, 2012.
.. [4] Hossain, M.R., Ashraf, M. and Padgett, J.E. "Risk-Based Seismic Performance Assessment of Yielding Shear Panel Device", Engineering Structures, 56, 1570-1579, 2013.

Code Developed by: Raquib Hossain, University of Queensland and Bangladesh University of Engineering and Technology
