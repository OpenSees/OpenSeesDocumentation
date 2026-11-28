.. _CycLiqCP:

CycLiqCP Material
*****************

.. tabs::

   .. tab:: Tcl

      .. function:: nDMaterial CycLiqCP $matTag $G0 $kappa $h $Mfc $dre1 $Mdc $dre2 $rdr $alpha $dir $ein <$rho>

   .. tab:: Python

      .. code-block:: python

         ops.nDMaterial('CycLiqCP', matTag, G0, kappa, h, Mfc, dre1, Mdc, dre2, rdr, alpha, dir, ein, <rho>)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $matTag, |integer|, unique nD material tag
   $G0, |float|, constant of the elastic shear modulus
   $kappa, |float|, bulk modulus
   $h, |float|, plastic modulus parameter
   $Mfc, |float|, stress ratio at failure in triaxial compression
   $dre1, |float|, coefficient of reversible dilatancy generation
   $Mdc, |float|, stress ratio at which the reversible dilatancy changes sign
   $dre2, |float|, coefficient of reversible dilatancy release
   $rdr, |float|, reference shear strain length
   $alpha, |float|, rate of decrease of the irreversible dilatancy
   $dir, |float|, coefficient of irreversible dilatancy potential
   $ein, |float|, initial void ratio
   $rho, |float|, "saturated mass density (optional: default = 0.0)"


.. rubric:: Discussion

This command is used to construct a CycLiqCP material [1]_. It is a cyclic elastoplastic model for large post-liquefaction deformation, integrated with a cutting-plane algorithm. The elastic moduli depend on the pressure, and the plasticity follows bounding surface theory. In regular solid elements (e.g. quad, brick) the response is drained; in u-p and SSP u-p coupled elements it is undrained or partially drained. The failure and maximum pre-stress surfaces are circles in the :math:`\pi` plane. The model has no state parameter, so its parameters depend on the density and confinement. It was validated against the VELACS centrifuge tests.

.. note::

   #. The material has an elastic stage, for the application of gravity, and a plastic stage, set with the **updateMaterialStage** command.

.. admonition:: Example:

   The following example defines a sand material, in kPa units.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            nDMaterial CycLiqCP 1 200.0 150.0 1.4 1.4 0.6 0.9 30.0 0.2 20.0 0.6 0.7 2.0

      .. tab:: Python

         .. code-block:: python

            ops.nDMaterial('CycLiqCP', 1, 200.0, 150.0, 1.4, 1.4, 0.6, 0.9, 30.0, 0.2, 20.0, 0.6, 0.7, 2.0)

.. [1] Zhang, J.M. and Wang, G. "Large Post-Liquefaction Deformation of Sand, Part I: Physical Mechanism, Constitutive Description and Numerical Algorithm", Acta Geotechnica, 7(2), 69-113, 2012.

Code Developed by: Rui Wang, Tsinghua University
