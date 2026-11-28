.. _J2BeamFiber:

J2BeamFiber Material
********************

.. tabs::

   .. tab:: Tcl

      .. function:: nDMaterial J2BeamFiber $matTag $E $v $sigmaY $Hiso $Hkin <$rho>

   .. tab:: Python

      .. code-block:: python

         ops.nDMaterial('J2BeamFiber', matTag, E, v, sigmaY, Hiso, Hkin, <rho>)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $matTag, |integer|, unique nD material tag
   $E, |float|, elastic modulus
   $v, |float|, Poisson ratio
   $sigmaY, |float|, yield stress
   $Hiso, |float|, isotropic hardening modulus
   $Hkin, |float|, kinematic hardening modulus
   $rho, |float|, "mass density (optional: default = 0.0)"


.. rubric:: Discussion

This command is used to construct a J2BeamFiber material, a J2 (von Mises) plasticity model with linear isotropic and kinematic hardening, formulated directly for the beam fiber stress state, i.e. with the axial and shear stresses of a fiber. It is the usual choice for steel fibers in an :ref:`NDFiber <NDFiberSection>` section, as no static condensation is needed.

.. note::

   #. The 2D or 3D beam fiber form is chosen from the dimension of the model.

.. admonition:: Example:

   The following example defines a steel J2BeamFiber material, in ksi units.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            nDMaterial J2BeamFiber 1 29000.0 0.3 60.0 0.0 145.73

      .. tab:: Python

         .. code-block:: python

            ops.nDMaterial('J2BeamFiber', 1, 29000.0, 0.3, 60.0, 0.0, 145.73)

Code Developed by: |mhs|
