:orphan:

.. warning::

   **DISABLED:** because of known issues and unreliable results, this material has been temporarily removed from the compiled versions of OpenSees (Tcl and Python). The command prints a message and fails. The source code remains available. This page is kept for reference, and is not linked from the :ref:`uniaxialMaterial` page.

.. _CFSSSWP:

CFSSSWP Material
****************

.. tabs::

   .. tab:: Tcl

      .. function:: uniaxialMaterial CFSSSWP $matTag $height $width $fuf $fyf $tf $Af $fus $fys $ts $np $ds $Vs $sc $dt $openingArea $openingLength

   .. tab:: Python

      .. code-block:: python

         ops.uniaxialMaterial('CFSSSWP', matTag, height, width, fuf, fyf, tf, Af, fus, fys, ts, np, ds, Vs, sc, dt, openingArea, openingLength)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $matTag, |integer|, unique uniaxial material tag
   $height, |float|, "height of the panel (mm)"
   $width, |float|, "width of the panel (mm)"
   $fuf, |float|, "tensile strength of the framing members (MPa)"
   $fyf, |float|, "yield strength of the framing members (MPa)"
   $tf, |float|, "framing thickness (mm)"
   $Af, |float|, "cross-section area of the framing members (mm^2)"
   $fus, |float|, "tensile strength of the steel sheathing (MPa)"
   $fys, |float|, "yield strength of the steel sheathing (MPa)"
   $ts, |float|, "sheathing thickness (mm)"
   $np, |float|, "number of sheathed sides, 1 or 2"
   $ds, |float|, "screw diameter (mm)"
   $Vs, |float|, "shear strength of the screws (N)"
   $sc, |float|, "screw spacing on the panel perimeter (mm)"
   $dt, |float|, "anchor bolt diameter (mm)"
   $openingArea, |float|, "total area of the openings (mm^2)"
   $openingLength, |float|, "cumulative length of the openings (mm)"


.. rubric:: Discussion

This command is used to construct a CFSSSWP material, which simulates the hysteretic response, shear strength vs lateral displacement, of a steel-sheathed cold-formed steel shear wall panel (CFS-SWP) [1]_ [2]_. The model has smooth curves, and includes strength and stiffness degradation and pinching.

The model consists of a backbone curve (states 1 and 2), hysteresis rules for the unloading-reloading paths (states 3 and 4), and deterioration rules. The maximum lateral shear strength and the associated displacement are computed from the panel properties with the analytical method for steel-sheathed panels of Yanagi and Yu, with the displacement from equation C2.1-1 of AISI S213-07, which accounts for the material properties, the thickness and geometry of the sheathing and framing, the stud spacing, and the size and spacing of the sheathing-to-framing connections. The stiffness deterioration is related to the strength deterioration, and defined in the same way.

The panel is modeled with a single nonlinear :ref:`zeroLength` element, with this material, connected to rigid truss elements that transmit the force to the boundary studs, which resist the axial tension and compression. The lateral stiffness and strength come directly from the zeroLength element, which greatly reduces the number of elements in the model.

.. figure:: figures/CFSWSWP/Model_parameters.jpg
   :align: center
   :width: 60%

   Unloading-reloading paths of the hysteresis model

.. figure:: figures/CFSWSWP/Deterioration.png
   :align: center
   :width: 60%

   Effect of the hysteretic damage on the shear strength vs lateral displacement response

.. figure:: figures/CFSWSWP/SWP.jpg
   :align: center
   :width: 90%

   Cold-formed steel shear wall panel details, and the equivalent OpenSees model


.. note::

   #. The input is in N and mm (MPa); the material gives the shear strength in N and the displacement in m.
   #. In the source, the parser reads 16 values, but the constructor takes only 15, with no anchor bolt diameter: **$dt** is passed as the opening area, **$openingArea** as the opening length, and **$openingLength** is ignored. This should be corrected if the material is re-enabled.

.. admonition:: Example:

   The following example shows the command for a 2440 mm by 1220 mm panel with steel sheathing on one side.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            uniaxialMaterial CFSSSWP 1 2440.0 1220.0 310.0 230.0 1.09 250.0 310.0 230.0 0.69 1 4.2 1350.0 152.0 12.7 0.0 0.0

      .. tab:: Python

         .. code-block:: python

            ops.uniaxialMaterial('CFSSSWP', 1, 2440.0, 1220.0, 310.0, 230.0, 1.09, 250.0, 310.0, 230.0, 0.69, 1, 4.2, 1350.0, 152.0, 12.7, 0.0, 0.0)

.. [1] Kechidi, S. and Bourahla, N. "Deteriorating Hysteresis Model for Cold-Formed Steel Shear Wall Panel Based on its Physical and Mechanical Characteristics", Thin-Walled Structures, 98, 421-430, 2016, doi:10.1016/j.tws.2015.09.022.
.. [2] Kechidi, S. "Hysteresis Model Development for Cold-Formed Steel Shear Wall Panel Based on Physical and Mechanical Characteristics", Master Thesis, University of Blida 1, Algeria, 2014.

Code Developed by: Smail Kechidi and Nouredine Bourahla, University of Blida 1, Algeria
