.. _PlasticDamageConcretePlaneStress:

PlasticDamageConcretePlaneStress Material
*****************************************

.. tabs::

   .. tab:: Tcl

      .. function:: nDMaterial PlasticDamageConcretePlaneStress $matTag $E $nu $ft $fc <$beta $Ap $An $Bn>

   .. tab:: Python

      .. code-block:: python

         ops.nDMaterial('PlasticDamageConcretePlaneStress', matTag, E, nu, ft, fc, <beta, Ap, An, Bn>)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $matTag, |integer|, unique nD material tag
   $E, |float|, elastic modulus
   $nu, |float|, Poisson ratio
   $ft, |float|, tensile strength
   $fc, |float|, compressive strength
   $beta $Ap $An $Bn, |float|, "plasticity and damage evolution parameters (optional: default = 0.6, 0.5, 2.0 and 0.75)"


.. rubric:: Discussion

This command is used to construct a PlasticDamageConcretePlaneStress material, a plane stress plastic-damage model for concrete, combining plasticity with separate tensile and compressive damage.

.. note::

   #. The four optional parameters must be given together.

.. admonition:: Example:

   The following example defines a concrete material in MPa.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            nDMaterial PlasticDamageConcretePlaneStress 1 30000.0 0.2 3.0 30.0

      .. tab:: Python

         .. code-block:: python

            ops.nDMaterial('PlasticDamageConcretePlaneStress', 1, 30000.0, 0.2, 3.0, 30.0)

Code Developed by: Thanh Do
