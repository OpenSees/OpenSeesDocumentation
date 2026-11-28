.. _rayleigh:

rayleigh Command
****************

This command is used to assign Rayleigh damping to all the elements and nodes that exist when it is called. The damping matrix of each element or node, :math:`\mathbf{D}`, is a combination of its mass and stiffness matrices:

.. math::

   \mathbf{D} = \alpha_M \mathbf{M} + \beta_K \mathbf{K}_{current} + \beta_{K_{init}} \mathbf{K}_{init} + \beta_{K_{comm}} \mathbf{K}_{commit}

.. tabs::

   .. tab:: Tcl

      .. function:: rayleigh $alphaM $betaK $betaKinit $betaKcomm

   .. tab:: Python

      .. code-block:: python

         ops.rayleigh(alphaM, betaK, betaKinit, betaKcomm)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $alphaM, |float|, factor applied to the mass matrix
   $betaK, |float|, factor applied to the current stiffness matrix
   $betaKinit, |float|, factor applied to the initial stiffness matrix
   $betaKcomm, |float|, factor applied to the stiffness matrix at the last committed step

.. note::

   #. The command replaces any damping factors already set at the elements and nodes, e.g. by an earlier **rayleigh** command or by the ``-rayleigh`` option of the :ref:`region` command.
   #. Only the elements and nodes that exist when the command is called are given the factors. Elements and nodes created afterwards are not.
   #. To assign Rayleigh damping to part of the model only, use the ``-rayleigh`` option of the :ref:`region` command.
   #. For a damping ratio :math:`\zeta` at two circular frequencies :math:`\omega_i` and :math:`\omega_j`, the mass and stiffness factors are :math:`\alpha_M = \zeta \frac{2 \omega_i \omega_j}{\omega_i + \omega_j}` and :math:`\beta = \zeta \frac{2}{\omega_i + \omega_j}`.
   #. Rayleigh damping based on the initial or current stiffness can give incorrect results in a nonlinear analysis with concentrated plasticity models [ChopraMcKenna2015]_.

.. admonition:: Example:

   The following example computes the first two modes of the model, and assigns 2% damping at their frequencies, using the mass and the committed stiffness.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            set zeta 0.02
            set lambda [eigen 2]
            set w1 [expr sqrt([lindex $lambda 0])]
            set w2 [expr sqrt([lindex $lambda 1])]
            set alphaM [expr $zeta*2.0*$w1*$w2/($w1+$w2)]
            set betaK  [expr $zeta*2.0/($w1+$w2)]
            rayleigh $alphaM 0.0 0.0 $betaK

      .. tab:: Python

         .. code-block:: python

            import math
            zeta = 0.02
            lam = ops.eigen(2)
            w1, w2 = math.sqrt(lam[0]), math.sqrt(lam[1])
            alphaM = zeta*2.0*w1*w2/(w1 + w2)
            betaK = zeta*2.0/(w1 + w2)
            ops.rayleigh(alphaM, 0.0, 0.0, betaK)

Code Developed by: |fmk|
