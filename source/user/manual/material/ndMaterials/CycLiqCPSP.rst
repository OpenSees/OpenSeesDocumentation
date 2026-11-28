.. _CycLiqCPSP:

CycLiqCPSP Material
*******************

.. tabs::

   .. tab:: Tcl

      .. function:: nDMaterial CycLiqCPSP $matTag $G0 $kappa $h $M $dre1 $dre2 $rdr $alpha $dir $lambdac $ksi $e0 $np $nd $ein <$rho>

   .. tab:: Python

      .. code-block:: python

         ops.nDMaterial('CycLiqCPSP', matTag, G0, kappa, h, M, dre1, dre2, rdr, alpha, dir, lambdac, ksi, e0, np, nd, ein, <rho>)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $matTag, |integer|, unique nD material tag
   $G0, |float|, constant of the elastic shear modulus
   $kappa, |float|, bulk modulus
   $h, |float|, plastic modulus parameter
   $M, |float|, critical state stress ratio
   $dre1, |float|, coefficient of reversible dilatancy generation
   $dre2, |float|, coefficient of reversible dilatancy release
   $rdr, |float|, reference shear strain length
   $alpha, |float|, rate of decrease of the irreversible dilatancy
   $dir, |float|, coefficient of irreversible dilatancy potential
   $lambdac $ksi, |float|, critical state constants
   $e0, |float|, void ratio at a confining pressure of 0
   $np, |float|, stress ratio constant of the peak mobilized stress
   $nd, |float|, stress ratio constant of the reversible dilatancy generation
   $ein, |float|, initial void ratio
   $rho, |float|, "saturated mass density (optional: default = 0.0)"


.. rubric:: Discussion

This command is used to construct a CycLiqCPSP material [1]_, an extension of :ref:`CycLiqCP <CycLiqCP>` with a state parameter, so that a single set of parameters represents sand at different densities and confinements. It is a cyclic elastoplastic model for large post-liquefaction deformation, integrated with a cutting-plane algorithm. The elastic moduli depend on the pressure, and the plasticity follows bounding surface theory. In regular solid elements (e.g. quad, brick) the response is drained; in u-p and SSP u-p coupled elements it is undrained or partially drained. The critical state, maximum stress ratio and reversible dilatancy surfaces are rounded triangles in the :math:`\pi` plane, similar to the Matsuoka-Nakai criterion.

.. note::

   #. The material has an elastic stage, for the application of gravity, and a plastic stage, set with the **updateMaterialStage** command.

.. admonition:: Example:

   The following example defines a sand material, in kPa units.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            nDMaterial CycLiqCPSP 1 200.0 0.008 1.8 1.25 0.5 5.0 0.15 20.0 1.0 0.019 0.7 0.934 1.1 7.8 0.75 2.0

      .. tab:: Python

         .. code-block:: python

            ops.nDMaterial('CycLiqCPSP', 1, 200.0, 0.008, 1.8, 1.25, 0.5, 5.0, 0.15, 20.0, 1.0, 0.019, 0.7, 0.934, 1.1, 7.8, 0.75, 2.0)

.. [1] Wang, R., Zhang, J.M. and Wang, G. "A Unified Plasticity Model for Large Post-Liquefaction Shear Deformation of Sand", Computers and Geotechnics, 59, 54-66, 2014.

Code Developed by: Rui Wang, Tsinghua University
