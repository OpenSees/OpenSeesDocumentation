Three-dimensional free-field element comparison
===============================================

This example compares the gravity and dynamic free-field response of a soil
column using :ref:`SSPbrickUP`, :ref:`brickUP <BrickUP>`,
:ref:`TenNodeTetrahedronUP`, and :ref:`SSPtetUP`. A mixed
``SSPbrickUP`` / ``SSPtetUP`` model is also included.

.. figure:: figures/freeField3D_schematic.png
   :alt: Layered three-dimensional free-field soil column with a water table, base motion input, and response comparison locations.
   :width: 800px
   :align: center

   Soil column used for the free-field response comparison.

Meshes
------

.. figure:: figures/freeField3D_meshes.png
   :alt: 3D free-field meshes for each element type, colored by soil layer.
   :width: 800px
   :align: center

   Meshes used for the 3D comparison, colored by soil layer.

Gravity results
---------------

Profiles at the end of the gravity stages for all five models.

.. figure:: figures/gravity_displacement_comparison_3D.png
   :alt: Final gravity displacement profiles versus elevation for all five models.
   :width: 800px
   :align: center

   Final gravity displacement profiles.

.. figure:: figures/gravity_pore_pressure_comparison_3D.png
   :alt: Final gravity pore-water pressure profiles versus elevation for all five models.
   :width: 800px
   :align: center

   Final gravity pore-water pressure profiles.

.. figure:: figures/gravity_stress_comparison_3D.png
   :alt: Final gravity effective stress profiles versus elevation for all five models.
   :width: 800px
   :align: center

   Final gravity effective stress profiles.

.. figure:: figures/gravity_strain_comparison_3D.png
   :alt: Final gravity strain profiles versus elevation for all five models.
   :width: 800px
   :align: center

   Final gravity strain profiles.

Dynamic results
---------------

Histories at mid-column (y = 15 m) and at the ground surface (y = 30 m) during the base motion.

.. figure:: figures/dynamic_displacement_history_comparison_3D.png
   :alt: Displacement histories at mid-column and ground surface for all five models.
   :width: 800px
   :align: center

   Displacement histories at mid-column and at the ground surface.

.. figure:: figures/dynamic_pore_pressure_history_comparison_3D.png
   :alt: Pore-water pressure histories at mid-column and ground surface for all five models.
   :width: 800px
   :align: center

   Pore-water pressure histories at mid-column and at the ground surface.

Tcl model files
---------------

* :download:`SSPbrickUP <freeField3D_SSPbrickUP.tcl>`
* :download:`brickUP <freeField3D_BrickUP.tcl>`
* :download:`TenNodeTetrahedronUP <freeField3D_TenNodeTetrahedronUP.tcl>`
* :download:`SSPtetUP <freeField3D_SSPtetUP.tcl>`
* :download:`Mixed SSPbrickUP / SSPtetUP <freeField3D_mixed.tcl>`

Input velocity record used by all Tcl models:
:download:`yerbaNSvelocity.out <yerbaNSvelocity.out>`.
Save this file in the same directory as the Tcl model files.

Python scripts
--------------

* :download:`Gravity-response comparison <plot_gravity_results_comparison_3D.py>`
* :download:`Dynamic-history comparison <plot_dynamic_history_comparison_3D.py>`
* :download:`Shared plotting utility <freefield_plot_utils.py>`
* :download:`Column schematic <freeField3D_schematic.py>`
* :download:`Mesh comparison <freeField3D_meshes.py>`

Keep the Python scripts together beside the ``results`` directory generated
by the Tcl models. The plotting scripts require NumPy and Matplotlib.
