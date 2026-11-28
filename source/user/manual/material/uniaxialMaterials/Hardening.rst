.. _Hardening:

Hardening Material
^^^^^^^^^^^^^^^^^^

This command constructs an elastoplastic uniaxial material with combined isotropic and kinematic hardening. Also accepted as ``Hardening2``.

.. tabs::

   .. tab:: Tcl

      .. function:: uniaxialMaterial Hardening $matTag $E $sigmaY $H_iso $H_kin <$eta>

   .. tab:: Python

      .. code-block:: python

         ops.uniaxialMaterial('Hardening', matTag, E, sigmaY, H_iso, H_kin, <eta>)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $matTag, |integer|, unique material tag
   $E, |float|, initial stiffness
   $sigmaY, |float|, yield stress
   $H_iso, |float|, isotropic hardening modulus
   $H_kin, |float|, kinematic hardening modulus
   $eta, |float|, "visco-plastic coefficient; accepted, but not used by the current implementation, which prints a warning if it is not zero (optional: default = 0.0)"

The post-yield slope is :math:`E(H_{iso}+H_{kin})/(E+H_{iso}+H_{kin})`. To match a ``Steel01``-style hardening ratio :math:`b` with kinematic hardening only (:math:`H_{iso}=0`), use :math:`H_{kin} = bE/(1-b)` (equivalently :math:`bE = EH_{kin}/(E+H_{kin})`); see `Elastoplastic Calibration <https://openseesdigital.com/2021/05/19/elastoplastic-calibration/>`_.

.. figure:: figures/Hardening/HardeningMaterial.gif
   :align: center
   :width: 60%

   Hardening material: combined linear kinematic and isotropic hardening

.. admonition:: Example

   1. **Tcl Code**

   .. code-block:: tcl

      uniaxialMaterial Hardening 1 3000.0 30.0 100.0 200.0

   2. **Python Code**

   .. code-block:: python

      ops.uniaxialMaterial('Hardening', 1, 3000.0, 30.0, 100.0, 200.0)

Code Developed by: |mhs|

Images Developed by: |silvia|
