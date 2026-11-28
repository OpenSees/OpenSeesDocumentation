.. _Viscous:

Viscous Material
****************

.. tabs::

   .. tab:: Tcl

      .. function:: uniaxialMaterial Viscous $matTag $C $alpha <$minVel>

   .. tab:: Python

      .. code-block:: python

         ops.uniaxialMaterial('Viscous', matTag, C, alpha, <minVel>)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $matTag, |integer|, unique uniaxial material tag
   $C, |float|, damping coefficient
   $alpha, |float|, "power factor; 1 gives linear damping"
   $minVel, |float|, "minimum velocity used to compute the tangent, which avoids an infinite tangent at zero velocity when alpha < 1 (optional: default = 1.0e-11)"


.. rubric:: Discussion

This command is used to construct a Viscous material, whose stress depends on the strain rate [1]_:

.. math::

   \sigma = C \, \text{sgn}(\dot \varepsilon) \, |\dot \varepsilon|^{\alpha}

.. note::

   #. Use the material in a transient analysis; in a static analysis the strain rate is zero.
   #. For a damper with an elastic spring in series, use :ref:`ViscousDamper <ViscousDamper>`.

.. admonition:: Example:

   The following example defines a nonlinear viscous material with a damping coefficient of **100.0** and a power factor of **0.35**.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            uniaxialMaterial Viscous 1 100.0 0.35

      .. tab:: Python

         .. code-block:: python

            ops.uniaxialMaterial('Viscous', 1, 100.0, 0.35)

.. [1] Pekcan, G., Mander, J.B. and Chen, S.S. "Fundamental Considerations for the Design of Non-Linear Viscous Dampers", Earthquake Engineering and Structural Dynamics, 28, 1405-1425, 1999 (Eq. 9).

Code Developed by: Mehrdad Sasani, Northeastern University
