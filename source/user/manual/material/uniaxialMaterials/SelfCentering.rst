.. _SelfCentering:

SelfCentering Material
**********************

.. tabs::

   .. tab:: Tcl

      .. function:: uniaxialMaterial SelfCentering $matTag $k1 $k2 $sigAct $beta <$epsSlip> <$epsBear> <$rBear>

   .. tab:: Python

      .. code-block:: python

         ops.uniaxialMaterial('SelfCentering', matTag, k1, k2, sigAct, beta, <epsSlip>, <epsBear>, <rBear>)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $matTag, |integer|, unique uniaxial material tag
   $k1, |float|, initial stiffness
   $k2, |float|, "post-activation stiffness, 0 < k2 < k1"
   $sigAct, |float|, forward activation stress (or force)
   $beta, |float|, ratio of the forward to the reverse activation stress (or force)
   $epsSlip, |float|, "slip strain (or deformation); 0 for no slip (optional: default = 0)"
   $epsBear, |float|, "bearing strain (or deformation); 0 for no bearing (optional: default = 0)"
   $rBear, |float|, "ratio of the bearing stiffness to the initial stiffness k1 (optional: default = 0)"


.. rubric:: Discussion

This command is used to construct a SelfCentering material, a flag-shaped hysteretic model with optional non-recoverable slip and an optional stiffness increase at large strains (bearing).

The material is mainly used to model self-centering energy-dissipative (SCED) braces [1]_ [2]_. The slip option models the slippage of an external friction fuse, which limits the force in the brace and causes non-recoverable deformation above a given strain. The bearing option approximately models bolt bearing in the brace or fuse mechanisms, which causes a steep increase in stiffness; it is intended as a flag that bearing occurred, since the brace should be designed so that bearing does not occur in practice. The material can also be used for other systems with a flag-shaped response, e.g. rocking walls, as a moment-rotation relationship.

.. figure:: figures/SelfCentering/SC1.png
   :align: center
   :width: 60%

   Backbone and hysteresis, with the slip and bearing options

.. figure:: figures/SelfCentering/SC2.png
   :align: center
   :width: 60%

   Brace hysteresis under the El Centro record: example of the response

.. figure:: figures/SelfCentering/SC7.png
   :align: center
   :width: 60%

   Brace hysteresis under the El Centro record: example with slip and bearing


.. admonition:: Example:

   The following example defines a self-centering brace with an initial stiffness of **100000.0**, a post-activation stiffness of **5000.0**, an activation force of **350.0**, and a ratio of forward to reverse activation force of **0.8**.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            uniaxialMaterial SelfCentering 1 100000.0 5000.0 350.0 0.8

      .. tab:: Python

         .. code-block:: python

            ops.uniaxialMaterial('SelfCentering', 1, 100000.0, 5000.0, 350.0, 0.8)

.. [1] Christopoulos, C., Tremblay, R., Kim, H.-J. and Lacerte, M. "Self-Centering Energy Dissipative Bracing System for the Seismic Resistance of Structures: Development and Validation", Journal of Structural Engineering, ASCE, 134(1), 96-107, 2008.
.. [2] Tremblay, R., Lacerte, M. and Christopoulos, C. "Seismic Response of Multistory Buildings with Self-Centering Energy Dissipative Steel Braces", Journal of Structural Engineering, ASCE, 134(1), 108-120, 2008.

Code Developed by: Jeff Erochko, University of Toronto
