:orphan:

.. warning::

   **DISABLED:** because of known issues and unreliable results, this material has been temporarily removed from the compiled versions of OpenSees (Tcl and Python). The command prints a message and fails. The source code remains available. This page is kept for reference, and is not linked from the :ref:`uniaxialMaterial` page.

.. _CFSWSWP:

CFSWSWP Material
****************

.. tabs::

   .. tab:: Tcl

      .. function:: uniaxialMaterial CFSWSWP $matTag $height $width $fuf $tf $Ife $Ifi $ts $np $ds $Vs $sc $nc $type $openingArea $openingLength

   .. tab:: Python

      .. code-block:: python

         ops.uniaxialMaterial('CFSWSWP', matTag, height, width, fuf, tf, Ife, Ifi, ts, np, ds, Vs, sc, nc, type, openingArea, openingLength)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $matTag, |integer|, unique uniaxial material tag
   $height, |float|, "height of the panel (mm)"
   $width, |float|, "width of the panel (mm)"
   $fuf, |float|, "tensile strength of the framing members (MPa)"
   $tf, |float|, "framing thickness (mm)"
   $Ife, |float|, "moment of inertia of the double end stud (mm^4)"
   $Ifi, |float|, "moment of inertia of the intermediate stud (mm^4)"
   $ts, |float|, "sheathing thickness (mm)"
   $np, |float|, "number of sheathed sides, 1 or 2"
   $ds, |float|, "screw diameter (mm)"
   $Vs, |float|, "shear strength of the screws (N)"
   $sc, |float|, "screw spacing on the panel perimeter (mm)"
   $nc, |float|, total number of screws on the panel perimeter
   $type, |float|, "wood sheathing type: 1 DFP, 2 OSB, 3 CSP"
   $openingArea, |float|, "total area of the openings (mm^2)"
   $openingLength, |float|, "cumulative length of the openings (mm)"


.. rubric:: Discussion

This command is used to construct a CFSWSWP material, which simulates the hysteretic response, shear strength vs lateral displacement, of a wood-sheathed cold-formed steel shear wall panel (CFS-SWP) [1]_ [2]_. The model has smooth curves, and includes strength and stiffness degradation and pinching.

The model consists of a backbone curve (states 1 and 2), hysteresis rules for the unloading-reloading paths (states 3 and 4), and deterioration rules. The maximum lateral shear strength and the associated displacement are computed from the panel properties with the analytical method for wood-sheathed panels of Xu and Martinez [3]_, which accounts for the material properties, the thickness and geometry of the sheathing and framing, the stud spacing, and the size and spacing of the sheathing-to-framing connections. The stiffness deterioration is related to the strength deterioration, and defined in the same way.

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

.. admonition:: Example:

   The following example shows the command for a 2440 mm by 1220 mm panel with OSB sheathing on one side.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            uniaxialMaterial CFSWSWP 1 2440.0 1220.0 310.0 1.09 69.0e4 34.5e4 11.0 1 4.2 1350.0 152.0 36 2 0.0 0.0

      .. tab:: Python

         .. code-block:: python

            ops.uniaxialMaterial('CFSWSWP', 1, 2440.0, 1220.0, 310.0, 1.09, 69.0e4, 34.5e4, 11.0, 1, 4.2, 1350.0, 152.0, 36, 2, 0.0, 0.0)

.. [1] Kechidi, S. and Bourahla, N. "Deteriorating Hysteresis Model for Cold-Formed Steel Shear Wall Panel Based on its Physical and Mechanical Characteristics", Thin-Walled Structures, 98, 421-430, 2016, doi:10.1016/j.tws.2015.09.022.
.. [2] Kechidi, S. "Hysteresis Model Development for Cold-Formed Steel Shear Wall Panel Based on Physical and Mechanical Characteristics", Master Thesis, University of Blida 1, Algeria, 2014.
.. [3] Martinez, J. and Xu, L. "Strength and Stiffness Determination of Shear Wall Panels in Cold-Formed Steel Framing", Thin-Walled Structures, 44(10), 1084-1095, 2006.

Code Developed by: Smail Kechidi and Nouredine Bourahla, University of Blida 1, Algeria
