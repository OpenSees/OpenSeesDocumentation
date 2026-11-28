.. _AcousticMedium:

AcousticMedium Material
***********************

.. tabs::

   .. tab:: Tcl

      .. function:: nDMaterial AcousticMedium $matTag $K $rho <$gamma>

   .. tab:: Python

      .. code-block:: python

         ops.nDMaterial('AcousticMedium', matTag, K, rho, <gamma>)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $matTag, |integer|, unique nD material tag
   $K, |float|, bulk modulus of the acoustic medium
   $rho, |float|, mass density of the acoustic medium
   $gamma, |float|, "optional damping parameter (default = 0.0)"


.. rubric:: Discussion

This command is used to construct an AcousticMedium material, for the acoustic (fluid) elements used to model, e.g., water in fluid-structure interaction problems, in which the pressure is related to the volumetric strain by the bulk modulus.

.. admonition:: Example:

   The following example defines water, in N and m units.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            nDMaterial AcousticMedium 1 2.2e9 1000.0

      .. tab:: Python

         .. code-block:: python

            ops.nDMaterial('AcousticMedium', 1, 2.2e9, 1000.0)

Code Developed by: Quan Gu, Yichao Gao and Zhijian Qiu, Xiamen University
