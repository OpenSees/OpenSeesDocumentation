.. _LimitState:

LimitState Material
*******************

.. tabs::

   .. tab:: Tcl

      .. function:: uniaxialMaterial LimitState $matTag $s1p $e1p $s2p $e2p <$s3p $e3p> $s1n $e1n $s2n $e2n <$s3n $e3n> $pinchX $pinchY $damage1 $damage2 <$beta> <$curveTag $curveType <$degrade>>

   .. tab:: Python

      .. code-block:: python

         ops.uniaxialMaterial('LimitState', matTag, s1p, e1p, s2p, e2p, <s3p, e3p>, s1n, e1n, s2n, e2n, <s3n, e3n>, pinchX, pinchY, damage1, damage2, <beta>, <curveTag, curveType, <degrade>>)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $matTag, |integer|, unique uniaxial material tag
   $s1p $e1p ..., |float|, "stress and strain (or force and deformation) of the points of the positive envelope; the third point is optional"
   $s1n $e1n ..., |float|, "stress and strain (or force and deformation) of the points of the negative envelope (negative values); the third point is optional"
   $pinchX, |float|, pinching factor for strain (or deformation) during reloading
   $pinchY, |float|, pinching factor for stress (or force) during reloading
   $damage1, |float|, "damage due to ductility: D1 (mu - 1)"
   $damage2, |float|, "damage due to energy: D2 (Ei / Eult)"
   $beta, |float|, "power used to determine the degraded unloading stiffness based on ductility, mu^(-beta) (optional: default = 0.0)"
   $curveTag, |integer|, "tag of the limit curve, defined with the limitCurve command, that defines the limit surface (optional)"
   $curveType, |integer|, "type of limit curve: 0 no curve, 1 axial curve, any other value for other curves"
   $degrade, |integer|, "1 to force degradation in the opposite direction as well (optional: default = 0)"


.. rubric:: Discussion

This command is used to construct a LimitState material, a uniaxial hysteretic material with pinching of force and deformation, damage due to ductility and energy, and degraded unloading stiffness based on ductility, as for the :ref:`Hysteretic <Hysteretic>` material, whose failure is defined by an associated limit curve [1]_. When the limit curve is reached, e.g. a shear or axial failure surface of a reinforced concrete column, the response degrades.

.. note::

   #. The limit curve, given by **$curveTag** and **$curveType**, can only be given with the three point envelope and **$beta**.
   #. The limit curve is defined with the **limitCurve** command, which is not yet documented in this manual.
   #. In versions up to 3.8.0, creating the material without a limit curve crashes OpenSees; this is fixed in later versions.

.. admonition:: Example:

   The following example defines a LimitState material with a trilinear envelope and no limit curve.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            uniaxialMaterial LimitState 1 10.0 0.01 15.0 0.03 20.0 0.06 -10.0 -0.01 -15.0 -0.03 -20.0 -0.06 0.5 0.5 0.0 0.0 0.0

      .. tab:: Python

         .. code-block:: python

            ops.uniaxialMaterial('LimitState', 1, 10.0, 0.01, 15.0, 0.03, 20.0, 0.06, -10.0, -0.01, -15.0, -0.03, -20.0, -0.06, 0.5, 0.5, 0.0, 0.0, 0.0)

.. [1] Elwood, K.J. and Moehle, J.P. "Shake Table Tests and Analytical Studies on the Gravity Load Collapse of Reinforced Concrete Frames", PEER Report 2003/01, University of California, Berkeley, 2003.

Code Developed by: Ken Elwood, University of British Columbia
