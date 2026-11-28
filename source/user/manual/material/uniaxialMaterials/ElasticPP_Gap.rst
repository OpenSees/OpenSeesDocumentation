.. _ElasticPP_Gap:

Elastic-Perfectly Plastic Gap Material
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

This command constructs an elastic-perfectly plastic gap uniaxial material.

.. tabs::

   .. tab:: Tcl

      .. function:: uniaxialMaterial ElasticPPGap $matTag $E $Fy $gap <$eta damage>

   .. tab:: Python

      .. code-block:: python

         ops.uniaxialMaterial('ElasticPPGap', matTag, E, Fy, gap, <eta, 'damage'>)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $matTag, |integer|, unique material tag
   $E, |float|, initial stiffness
   $Fy, |float|, yield force
   $gap, |float|, initial gap
   $eta, |float|, optional damping tangent (default 0.0)
   damage, |string|, optional ``damage`` flag to enable damage behavior

.. figure:: figures/ElasticPP_Gap/ElasticPPGap.gif
   :align: center
   :width: 60%

   Elastic-perfectly plastic gap material: tension gap (left) and compression gap (right)

.. figure:: figures/ElasticPP_Gap/ElasticPPGapPlotA.png
   :align: center
   :width: 60%

   Cyclic response with noDamage: the gap is re-centered on reversal

.. figure:: figures/ElasticPP_Gap/ElasticPPGapPlotB.png
   :align: center
   :width: 60%

   Cyclic response with damage: the gap grows

.. admonition:: Example

   1. **Tcl Code**

   .. code-block:: tcl

      uniaxialMaterial ElasticPPGap 1 1000.0 10.0 0.01

   2. **Python Code**

   .. code-block:: python

      ops.uniaxialMaterial('ElasticPPGap', 1, 1000.0, 10.0, 0.01)

Code Developed by: Kevin Mackie, University of Central Florida
