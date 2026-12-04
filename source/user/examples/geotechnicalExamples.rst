.. _lblGeotechnicalExamples:

Geotechnical Examples
----------------------

The objective of the examples presented below is to demonstrate ways to model and analyze geotechnical systems using OpenSees. The examples cover a range of problems encountered in engineering practice, from relatively simple foundation and retaining wall analyses to more advanced simulations involving nonlinear soil behavior, liquefaction, and soil-structure interaction.

The examples illustrate modeling techniques, material and element selection, boundary conditions, loading procedures, and the interpretation of analysis results. They are intended to provide practicing engineers, researchers, and students with a starting point for developing their own models and to demonstrate the capabilities of OpenSees for geotechnical engineering applications.

.. note::

   If you have suggestions for alternative modeling approaches, improvements to the examples, or strong disagreements with the approaches presented, we encourage you to open an issue in the OpenSees Documentation GitHub repository. Feedback from practicing engineers and researchers is particularly welcome and will help improve the quality and practical relevance of these examples.


.. toctree::
   :maxdepth: 1

   geotechnicalExamples/laterallyLoadedPile
   geotechnicalExamples/lateralSpreading   
   geotechnicalExamples/1D_Consolidation
   geotechnicalExamples/cantileveredSheetPileWalls   
   geotechnicalExamples/effectiveStressSiteResponse
   geotechnicalExamples/siteResponse3D

Examples Set we are **Striving** to Develop:


.. list-table:: Geotechnical Engineering Examples
   :widths: 30 70
   :header-rows: 1

   * - Category
     - Examples (Priority)
   * - **Shallow Foundations**
     - * Bearing Capacity (Very High)
       * Settlement (Very High)
       * Foundation Uplift, Sliding and Rocking (High)
   * - **Deep Foundations**
     - * Axially Loaded Piles (Very High)
       * Laterally Loaded Piles (Very High) `[Wiki link] <https://opensees.ist.berkeley.edu/wiki/index.php?title=Laterally-Loaded_Pile_Foundation>`__
       * Pile Groups (High)
       * Lateral Spreading (High) `[Wiki link] <https://opensees.ist.berkeley.edu/wiki/index.php?title=Deep_Foundation_Subject_to_Lateral_Spreading>`__
   * - **Earth Retaining Structures**
     - * Cantilevered Sheet Pile Walls (Very High) `[Wiki link] <https://opensees.ist.berkeley.edu/wiki/index.php?title=Excavation_Supported_by_Cantilevered_Sheet_Pile_Wall>`__
       * Anchored Walls (High)
       * Braced Excavations (Very High)
   * - **Site Response and Liquefaction**
     - * Linear Site Response (High)
       * Nonlinear Total Stress Analysis (Very High) `[Wiki link] <https://opensees.ist.berkeley.edu/wiki/index.php?title=2D_Total_Stress_Site_Response_Analysis_of_a_Layered_Soil_Column>`__
       * Effective Stress Analysis (Very High) `[Wiki link] <https://opensees.ist.berkeley.edu/wiki/index.php?title=2D_Effective_Stress_Site_Response_Analysis_of_a_Layered_Soil_Column>`__
       * 3D Site Response of Sloping Ground (Moderate) `[Wiki link] <https://opensees.ist.berkeley.edu/wiki/index.php?title=3D_Site_Response_Analysis_of_Sloping_Ground>`__
       * Liquefaction-Induced Settlement (High)
   * - **Slope Stability**
     - * Static Stability Using Strength Reduction (Very High)
       * Dynamic Effective Stress Analysis (High) `[Wiki link] <https://opensees.ist.berkeley.edu/wiki/index.php?title=Dynamic_Effective_Stress_Analysis_of_a_Slope>`__
   * - **Settlement and Consolidation**
     - * One-dimensional Consolidation (High) `[Wiki link] <https://opensees.ist.berkeley.edu/wiki/index.php?title=One-dimensional_Consolidation>`__
       * Staged Embankment Construction (High)
   * - **Soil-Structure Interaction**
     - * Seismic Soil-Structure Interaction (High)
       * Dynamic Foundation Impedance (High)
   * - **Underground Structures**
     - * Tunnel Excavation (Moderate)
       * Seepage and Groundwater Flow (Moderate)
   * - **Experimental Simulation**
     - * Centrifuge Test Simulation (Low) `[Wiki link] <https://opensees.ist.berkeley.edu/wiki/index.php?title=Simulating_a_Centrifuge_Test>`__
       

The priorities reflect the anticipated usefulness of the examples to practicing geotechnical engineers:

* **Very High:** Common engineering problems encountered in practice.
* **High:** Important but more specialized engineering applications.
* **Moderate:** Advanced or less frequently encountered applications.
* **Low:** Primarily of interest to researchers.

Examples with Wiki links are candidates for migration, modernization,
and verification. Examples without links are proposed additions.

