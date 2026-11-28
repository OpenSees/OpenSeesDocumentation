.. _Coulomb:

Coulomb Friction
^^^^^^^^^^^^^^^^

This command is used to construct a Coulomb friction model object. Coulomb's law of friction states that kinetic friction is independent of the sliding velocity, so the coefficient of friction is constant.

.. tabs::

   .. tab:: Tcl

      .. function:: frictionModel Coulomb $frnTag $mu

   .. tab:: Python

      .. code-block:: python

         ops.frictionModel('Coulomb', frnTag, mu)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $frnTag, |integer|, unique friction model tag
   $mu, |float|, coefficient of friction

.. admonition:: Example

   A Coulomb friction model with a coefficient of friction of 0.1.

   1. **Tcl Code**

   .. code-block:: tcl

      frictionModel Coulomb 1 0.1

   2. **Python Code**

   .. code-block:: python

      ops.frictionModel('Coulomb', 1, 0.1)

Code Developed by: |andreas| at University of California, Berkeley.
