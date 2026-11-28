.. _Isolator2springSection:

Isolator2spring Section
***********************

.. tabs::

   .. tab:: Tcl

      .. function:: section Isolator2spring $secTag $tol $k1 $Fy $k2 $kv $hb $Pe <$Po>

   .. tab:: Python

      .. code-block:: python

         ops.section('Isolator2spring', secTag, tol, k1, Fy, k2, kv, hb, Pe, <Po>)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $secTag, |integer|, unique section tag
   $tol, |float|, tolerance of the iterations of the element
   $k1, |float|, initial elastic stiffness in the horizontal direction
   $Fy, |float|, yield force
   $k2, |float|, post-yield stiffness
   $kv, |float|, nominal stiffness in the vertical direction
   $hb, |float|, total height of the elastomeric bearing
   $Pe, |float|, Euler buckling load of the bearing
   $Po, |float|, "axial load at which the nominal yield strength is reached (optional: default = 0.0)"


.. rubric:: Discussion

This command is used to construct an Isolator2spring section, the two-spring model of Koh and Kelly for the buckling of elastomeric bearings, with a nonlinear horizontal spring and a vertical spring, which represents the reduction of the horizontal stiffness with axial load, and the vertical-horizontal coupling, including buckling, of the bearing.

.. note::

   #. The section is for 2D models: use it with a zeroLengthSection element, and constrain the bearing against rotation. The local x axis is in the shear direction and the local y axis in the axial direction.
   #. Suggested **$tol**: 1.0e-12 to 1.0e-10.
   #. Element recorder responses: **force**, **basicForce** and **deformation**.
   #. **Iso2spring** is another name for this section. In versions up to 3.8.0, Tcl only accepts **Iso2spring**, and Python only **Isolator2spring**.

.. admonition:: Example:

   The following example defines an elastomeric bearing section.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            section Isolator2spring 1 1.0e-6 100.0 50.0 10.0 500.0 6.0 200.0 0.0

      .. tab:: Python

         .. code-block:: python

            ops.section('Isolator2spring', 1, 1.0e-6, 100.0, 50.0, 10.0, 500.0, 6.0, 200.0, 0.0)

Code Developed by: Keri Ryan
