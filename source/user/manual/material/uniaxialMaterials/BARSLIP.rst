.. _BarSlip:

BarSlip Material
****************

.. tabs::

   .. tab:: Tcl

      .. function:: uniaxialMaterial BarSlip $matTag $fc $fy $Es $fu $Eh $db $ld $nb $width $depth <$ancLratio> $bsFlag $type <$damage $unit>

   .. tab:: Python

      .. code-block:: python

         ops.uniaxialMaterial('BarSlip', matTag, fc, fy, Es, fu, Eh, db, ld, nb, width, depth, ancLratio, bsFlag, type, damage, unit)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $matTag, |integer|, unique uniaxial material tag
   $fc, |float|, "compressive strength of the anchoring concrete (positive)"
   $fy, |float|, "yield strength of the reinforcing steel (positive)"
   $Es, |float|, elastic modulus of the reinforcing steel
   $fu, |float|, "ultimate strength of the reinforcing steel (positive)"
   $Eh, |float|, hardening modulus of the reinforcing steel
   $db, |float|, diameter of the reinforcing bars
   $ld, |float|, development length of the reinforcing bars
   $nb, |integer|, number of anchored bars
   $width, |float|, "width of the member (beam or column), perpendicular to the plane of the bending"
   $depth, |float|, "depth of the flexural member, perpendicular to the bars, in the plane of the bending"
   $ancLratio, |float|, "ratio of the anchorage length to the joint dimension in the direction of the bars (optional: default = 1.0)"
   $bsFlag, |string|, "relative bond strength: **Strong** or **Weak**"
   $type, |string|, "location of the bars: **beamtop**, **beambot** or **column**"
   $damage, |string|, "strength degradation: **Damage1** (linear), **Damage2** (logarithmic) or **NoDamage** (optional: default = Damage1)"
   $unit, |string|, "units of the stresses: **psi**, **MPa**, **Pa**, **psf**, **ksi** or **ksf** (optional: see note 3)"


.. rubric:: Discussion

This command is used to construct a BarSlip material, which models the bar stress vs slip response of reinforcing bars anchored in a beam-column joint. The material is built on the :ref:`Pinching4 <Pinching4>` material, with the envelope and the cyclic parameters computed from the bar, concrete and joint properties, and predefined bond strengths.

The envelope does not degrade by itself, but once the slip exceeds 3 mm (0.12 in), cyclic strength degradation starts. The unloading and reloading stiffnesses also degrade. The tangent stiffness is always positive.

.. note::

   #. The strength degradation is defined differently than in Pinching4. The degradation parameters are set by the model and cannot be changed. With **NoDamage**, there is no stiffness or strength degradation.
   #. **$damage** and **$unit** must be given together.
   #. The predefined bond strengths need the units of the stresses. If **$unit** is not given, psi are assumed if **$fc** is at least 1000, and MPa otherwise. The units of length must be consistent with those of the stresses, e.g. inches with psi, and mm with MPa.

.. admonition:: Example:

   The following example defines a BarSlip material for four 1.0 in. bars anchored in a column, in psi and inch units, then the same in MPa and mm with no degradation.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            uniaxialMaterial BarSlip 1 4000.0 60000.0 29000000.0 90000.0 300000.0 1.0 30.0 4 24.0 24.0 strong column
            uniaxialMaterial BarSlip 2 27.6 414.0 200000.0 620.0 2000.0 25.0 750.0 4 600.0 600.0 strong column NoDamage MPa

      .. tab:: Python

         .. code-block:: python

            ops.uniaxialMaterial('BarSlip', 1, 4000.0, 60000.0, 29000000.0, 90000.0, 300000.0, 1.0, 30.0, 4, 24.0, 24.0, 'strong', 'column')
            ops.uniaxialMaterial('BarSlip', 2, 27.6, 414.0, 200000.0, 620.0, 2000.0, 25.0, 750.0, 4, 600.0, 600.0, 'strong', 'column', 'NoDamage', 'MPa')

Code Developed by: Nilanjan Mitra
