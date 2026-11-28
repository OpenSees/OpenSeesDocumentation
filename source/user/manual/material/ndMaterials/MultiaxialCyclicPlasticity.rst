.. _MultiaxialCyclicPlasticity:

MultiaxialCyclicPlasticity Material
***********************************

.. tabs::

   .. tab:: Tcl

      .. function:: nDMaterial MultiaxialCyclicPlasticity $matTag $rho $K $G $Su $Ho $h $m $beta $KCoeff <$eta>

   .. tab:: Python

      .. code-block:: python

         ops.nDMaterial('MultiaxialCyclicPlasticity', matTag, rho, K, G, Su, Ho, h, m, beta, KCoeff, <eta>)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $matTag, |integer|, unique nD material tag
   $rho, |float|, mass density
   $K, |float|, bulk modulus
   $G, |float|, maximum (small strain) shear modulus
   $Su, |float|, "undrained shear strength; the radius of the bounding surface is R = sqrt(8/3) Su"
   $Ho, |float|, linear kinematic hardening modulus of the bounding surface
   $h, |float|, hardening parameter
   $m, |float|, hardening parameter
   $beta, |float|, "integration parameter, usually 0.5"
   $KCoeff, |float|, coefficient of earth pressure at rest K0
   $eta, |float|, "viscosity parameter (optional: default = 0.0)"


.. rubric:: Discussion

This command is used to construct a MultiaxialCyclicPlasticity material, a multiaxial bounding surface plasticity model for the cyclic response of clays.

.. note::

   #. The material has an elastic stage, for the application of gravity, and a plastic stage, set with the **updateMaterialStage** command.

.. admonition:: Example:

   The following example defines a clay material, in kPa units.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            nDMaterial MultiaxialCyclicPlasticity 1 1.8 50000.0 20000.0 40.0 0.0 1.0 1.0 0.5 0.5

      .. tab:: Python

         .. code-block:: python

            ops.nDMaterial('MultiaxialCyclicPlasticity', 1, 1.8, 50000.0, 20000.0, 40.0, 0.0, 1.0, 1.0, 0.5, 0.5)

Code Developed by: Gang Wang and Nicholas Sitar, UC Berkeley
