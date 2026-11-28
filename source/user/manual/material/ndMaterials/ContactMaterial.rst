.. _ContactMaterial:

ContactMaterial2D and ContactMaterial3D Materials
*************************************************

.. tabs::

   .. tab:: Tcl

      .. function:: nDMaterial ContactMaterial2D $matTag $mu $G $c $t

      .. function:: nDMaterial ContactMaterial3D $matTag $mu $G $c $t

   .. tab:: Python

      .. code-block:: python

         ops.nDMaterial('ContactMaterial2D', matTag, mu, G, c, t)
         ops.nDMaterial('ContactMaterial3D', matTag, mu, G, c, t)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $matTag, |integer|, unique nD material tag
   $mu, |float|, interface friction coefficient
   $G, |float|, interface stiffness parameter
   $c, |float|, interface cohesive intercept
   $t, |float|, interface tensile strength


.. rubric:: Discussion

These commands are used to construct contact materials, which define the frictional interface for the 2D and 3D contact elements: ContactMaterial2D for the SimpleContact2D and BeamContact2D elements, and ContactMaterial3D for the SimpleContact3D and BeamContact3D elements. The interface allows sticking, frictional slip and separation, with a regularized Coulomb friction law [1]_.

.. note::

   #. The element recorder responses are those of the contact elements.

.. admonition:: Example:

   The following example defines 2D and 3D contact materials with a friction coefficient of **0.4**.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            nDMaterial ContactMaterial2D 1 0.4 1000.0 0.0 0.0
            nDMaterial ContactMaterial3D 2 0.4 1000.0 0.0 0.0

      .. tab:: Python

         .. code-block:: python

            ops.nDMaterial('ContactMaterial2D', 1, 0.4, 1000.0, 0.0, 0.0)
            ops.nDMaterial('ContactMaterial3D', 2, 0.4, 1000.0, 0.0, 0.0)

.. [1] Wriggers, P. "Computational Contact Mechanics", John Wiley & Sons, 2002.

Code Developed by: Kathryn Petek, University of Washington
