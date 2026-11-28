.. _BoucWen:

BoucWen Material
****************

.. tabs::

   .. tab:: Tcl

      .. function:: uniaxialMaterial BoucWen $matTag $alpha $ko $n $gamma $beta $Ao $deltaA $deltaNu $deltaEta <$tol <$maxNumIter>>

   .. tab:: Python

      .. code-block:: python

         ops.uniaxialMaterial('BoucWen', matTag, alpha, ko, n, gamma, beta, Ao, deltaA, deltaNu, deltaEta, tol, maxNumIter)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $matTag, |integer|, unique uniaxial material tag
   $alpha, |float|, "ratio of the post-yield to the initial stiffness, 0 < alpha < 1"
   $ko, |float|, initial elastic stiffness
   $n, |float|, "parameter controlling the transition from linear to nonlinear response; the larger, the sharper (usually n >= 1)"
   $gamma, |float|, "parameter controlling the shape of the hysteresis loop (see note 1)"
   $beta, |float|, "parameter controlling the shape of the hysteresis loop (see note 1)"
   $Ao, |float|, parameter controlling the tangent stiffness
   $deltaA, |float|, parameter controlling the tangent stiffness (degradation of A)
   $deltaNu, |float|, strength degradation parameter
   $deltaEta, |float|, stiffness degradation parameter
   $tol, |float|, "tolerance of the Newton iterations used to solve for the hysteretic variable (optional: default = 1.0e-8)"
   $maxNumIter, |integer|, "maximum number of Newton iterations (optional: default = 20)"


.. rubric:: Discussion

This command is used to construct a BoucWen material, a smooth hysteretic model based on the Bouc-Wen model [1]_ [2]_, extended to include stiffness and strength degradation, as proposed by Baber and Noori [3]_. The force is

.. math::

   F = \alpha k_o u + (1 - \alpha) k_o z

where the hysteretic variable :math:`z` follows

.. math::

   \dot z = \frac{A \dot u - \nu \left( \beta |\dot u| |z|^{n-1} z + \gamma \dot u |z|^n \right)}{\eta}

and :math:`A = A_o - \delta_A e`, :math:`\nu = 1 + \delta_\nu e`, :math:`\eta = 1 + \delta_\eta e` degrade with the dissipated hysteretic energy :math:`e`. With :math:`\delta_A = \delta_\nu = \delta_\eta = 0` there is no degradation. The implementation follows Haukaas and Der Kiureghian [4]_.

.. note::

   #. The parameters :math:`\gamma` and :math:`\beta` control the shape of the loop. Usually :math:`-1 \le \gamma \le 1` and :math:`0 \le \beta \le 1`. The response is

      * softening if :math:`\beta + \gamma > 0`, with :math:`\beta - \gamma` of any sign;
      * hardening if :math:`\beta + \gamma < 0` and :math:`\beta - \gamma > 0`;
      * quasi-linear if :math:`\beta + \gamma = 0` and :math:`\beta - \gamma > 0`.
   #. **$tol** and **$maxNumIter** are optional; **$tol** must be given to give **$maxNumIter**.

.. admonition:: Example:

   The following example defines a BoucWen material with an initial stiffness of **100.0**, a post-yield stiffness ratio of **0.05**, and no degradation.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            uniaxialMaterial BoucWen 1 0.05 100.0 2.0 0.5 0.5 1.0 0.0 0.0 0.0

      .. tab:: Python

         .. code-block:: python

            ops.uniaxialMaterial('BoucWen', 1, 0.05, 100.0, 2.0, 0.5, 0.5, 1.0, 0.0, 0.0, 0.0)

.. [1] Bouc, R. "Mathematical Model for Hysteresis", Report to the Centre de Recherches Physiques, 16-25, Marseille, France, 1971.
.. [2] Wen, Y.-K. "Method for Random Vibration of Hysteretic Systems", Journal of the Engineering Mechanics Division, ASCE, 102(EM2), 249-263, 1976.
.. [3] Baber, T.T. and Noori, M.N. "Random Vibration of Degrading, Pinching Systems", Journal of Engineering Mechanics, ASCE, 111(8), 1010-1026, 1985.
.. [4] Haukaas, T. and Der Kiureghian, A. "Finite Element Reliability and Sensitivity Methods for Performance-Based Earthquake Engineering", PEER Report 2003/14, 2003.

Code Developed by: Terje Haukaas
