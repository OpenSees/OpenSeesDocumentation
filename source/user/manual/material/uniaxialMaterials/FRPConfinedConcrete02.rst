.. _FRPConfinedConcrete02:

FRPConfinedConcrete02 Material
******************************

.. tabs::

   .. tab:: Tcl

      .. function:: uniaxialMaterial FRPConfinedConcrete02 $matTag $fc0 $Ec $ec0 $ft $Ets $Unit

      .. function:: uniaxialMaterial FRPConfinedConcrete02 $matTag $fc0 $Ec $ec0 -Ultimate $fcc $ecu $ft $Ets $Unit

      .. function:: uniaxialMaterial FRPConfinedConcrete02 $matTag $fc0 $Ec $ec0 -JacketC $tfrp $Efrp $erup $R $ft $Ets $Unit

   .. tab:: Python

      .. code-block:: python

         ops.uniaxialMaterial('FRPConfinedConcrete02', matTag, fc0, Ec, ec0, ft, Ets, Unit)
         ops.uniaxialMaterial('FRPConfinedConcrete02', matTag, fc0, Ec, ec0, '-Ultimate', fcc, ecu, ft, Ets, Unit)
         ops.uniaxialMaterial('FRPConfinedConcrete02', matTag, fc0, Ec, ec0, '-JacketC', tfrp, Efrp, erup, R, ft, Ets, Unit)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $matTag, |integer|, unique uniaxial material tag
   $fc0, |float|, "compressive strength of the unconfined concrete (positive)"
   $Ec, |float|, elastic modulus of the concrete
   $ec0, |float|, "strain at the unconfined compressive strength (positive)"
   -Ultimate $fcc $ecu, |float|, "the ultimate stress and strain of the FRP-confined concrete, given directly (positive)"
   -JacketC $tfrp $Efrp $erup $R, |float|, "the FRP jacket of a circular section: thickness, elastic modulus, hoop rupture strain, and radius of the section; the ultimate stress and strain are then computed"
   $ft, |float|, tensile strength of the concrete
   $Ets, |float|, stiffness of the tension softening branch
   $Unit, |integer|, "units: 1 for N, mm and MPa; 0 for kip, in and ksi"


.. rubric:: Discussion

This command is used to construct an FRPConfinedConcrete02 material, a uniaxial model of FRP-confined concrete. The envelope in compression follows the design-oriented model of Teng et al. [1]_, and the cyclic behaviour that of Lam and Teng [2]_. The model has been used to simulate FRP-confined concrete columns [3]_. Without the **-Ultimate** or **-JacketC** options, the material represents unconfined concrete.

* With **-Ultimate**, the ultimate stress and strain of the confined concrete are given.
* With **-JacketC**, they are computed from the properties of the FRP jacket of a circular section.

.. note::

   #. **The order of the first three values is** :math:`f_{c0}`, :math:`E_c`, :math:`\varepsilon_{c0}`. The usage message printed by the program lists them as fc0, ec0, Ec, which is not the order in which they are used.
   #. The stresses and strains are given as positive values.
   #. This material replaces FRPConfinedConcrete, which is disabled.

.. admonition:: Example:

   The following example defines an unconfined concrete, then the same concrete confined by an FRP jacket, in N and mm units.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            uniaxialMaterial FRPConfinedConcrete02 1 39.6 30000.0 0.002 3.0 1500.0 1
            uniaxialMaterial FRPConfinedConcrete02 2 39.6 30000.0 0.002 -JacketC 0.68 240000.0 0.012 76.0 3.0 1500.0 1

      .. tab:: Python

         .. code-block:: python

            ops.uniaxialMaterial('FRPConfinedConcrete02', 1, 39.6, 30000.0, 0.002, 3.0, 1500.0, 1)
            ops.uniaxialMaterial('FRPConfinedConcrete02', 2, 39.6, 30000.0, 0.002, '-JacketC', 0.68, 240000.0, 0.012, 76.0, 3.0, 1500.0, 1)

.. [1] Teng, J.G., Jiang, T., Lam, L. and Luo, Y.Z. "Refinement of a Design-Oriented Stress-Strain Model for FRP-Confined Concrete", Journal of Composites for Construction, ASCE, 13(4), 269-278, 2009.
.. [2] Lam, L. and Teng, J.G. "Stress-Strain Model for FRP-Confined Concrete under Cyclic Axial Compression", Engineering Structures, 31(2), 308-321, 2009.
.. [3] Teng, J.G., Lam, L., Lin, G., Lu, J.Y. and Xiao, Q.G. "Numerical Simulation of FRP-Jacketed RC Columns Subjected to Cyclic and Seismic Loading", Journal of Composites for Construction, ASCE, 20(1), 04015021, 2015.

Code Developed by: Jia-Yun Lu, Southeast University, and Guan Lin, The Hong Kong Polytechnic University
