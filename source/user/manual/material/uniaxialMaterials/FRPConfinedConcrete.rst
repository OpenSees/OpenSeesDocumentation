:orphan:

.. warning::

   **DISABLED:** because of known issues and unreliable results, this material has been temporarily removed from the compiled versions of OpenSees (Tcl and Python). The command prints a message and fails. The source code remains available. This page is kept for reference, and is not linked from the :ref:`uniaxialMaterial` page.

.. _FRPConfinedConcrete:

FRPConfinedConcrete Material
****************************

.. tabs::

   .. tab:: Tcl

      .. function:: uniaxialMaterial FRPConfinedConcrete $matTag $fpc1 $fpc2 $epsc0 $D $c $Ej $Sj $tj $eju $S $fyl $fyh $dlong $dtrans $Es $v0 $k $useBuck

   .. tab:: Python

      .. code-block:: python

         ops.uniaxialMaterial('FRPConfinedConcrete', matTag, fpc1, fpc2, epsc0, D, c, Ej, Sj, tj, eju, S, fyl, fyh, dlong, dtrans, Es, v0, k, useBuck)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $matTag, |integer|, unique uniaxial material tag
   $fpc1, |float|, compressive strength of the concrete core
   $fpc2, |float|, compressive strength of the concrete cover
   $epsc0, |float|, strain at the unconfined concrete strength
   $D, |float|, diameter of the circular section
   $c, |float|, concrete cover
   $Ej, |float|, elastic modulus of the FRP jacket
   $Sj, |float|, "clear spacing of the FRP strips; 0 if the jacket is continuous"
   $tj, |float|, thickness of the FRP jacket
   $eju, |float|, rupture strain of the jacket
   $S, |float|, spacing of the stirrups
   $fyl, |float|, yield strength of the longitudinal bars
   $fyh, |float|, yield strength of the stirrups
   $dlong, |float|, diameter of the longitudinal bars
   $dtrans, |float|, diameter of the stirrups
   $Es, |float|, elastic modulus of the steel
   $v0, |float|, Poisson ratio of the concrete
   $k, |float|, "reduction factor, 0.5 to 0.8, of the rupture strain of the FRP"
   $useBuck, |float|, "include the failure of the FRP jacket due to buckling of the longitudinal bars: 0 no, 1 yes"


.. rubric:: Discussion

This command is used to construct an FRPConfinedConcrete material, a uniaxial model of concrete in circular sections confined by both an FRP jacket and steel stirrups. The confining pressure from the FRP and the steel, and the rupture of the jacket, are computed from the section, jacket and reinforcement properties. Optionally, the failure of the jacket caused by the buckling of the longitudinal bars is included.

The newer **FRPConfinedConcrete02** material is available, and can be used instead.

.. admonition:: Example:

   The following example shows the command for a 600 mm diameter section, in MPa and mm units.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            uniaxialMaterial FRPConfinedConcrete 1 -30.0 -30.0 -0.002 600.0 40.0 230000.0 0.0 1.0 0.015 100.0 500.0 500.0 20.0 10.0 200000.0 0.2 0.6 1

      .. tab:: Python

         .. code-block:: python

            ops.uniaxialMaterial('FRPConfinedConcrete', 1, -30.0, -30.0, -0.002, 600.0, 40.0, 230000.0, 0.0, 1.0, 0.015, 100.0, 500.0, 500.0, 20.0, 10.0, 200000.0, 0.2, 0.6, 1)

Code Developed by: Konstantinos G. Megalooikonomou, University of Roma Tre
