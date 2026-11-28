.. _ConcentratedPlasticity:

ConcentratedPlasticity Integration
**********************************

.. tabs::

   .. tab:: Tcl

      .. function:: beamIntegration ConcentratedPlasticity $tag $secTagI $secTagJ $secTagE

   .. tab:: Python

      .. code-block:: python

         ops.beamIntegration('ConcentratedPlasticity', tag, secTagI, secTagJ, secTagE)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $tag, |integer|, unique beam integration tag
   $secTagI, |integer|, "tag of the section for the plastic deformations of the hinge at end I (see note 1)"
   $secTagJ, |integer|, "tag of the section for the plastic deformations of the hinge at end J (see note 1)"
   $secTagE, |integer|, "tag of the elastic section for the element length (see note 2)"


.. rubric:: Discussion

This command is used to construct a ConcentratedPlasticity beamIntegration object. It places one plastic-rotation integration point at each end of the element, and three elastic-curvature integration points along its length.

.. note::

   #. The sections at the element ends represent finite plastic deformations: e.g. bending must be defined in terms of bending moment vs plastic rotation, and axial response in terms of axial force vs plastic axial deformation. As this integration combines flexibilities, rigid behaviour does not need to be added for the elastic deformation components, which are taken care of by the elastic segment.
   #. Use an elastic section, which defines the elastic moment-curvature and force-strain response.

.. admonition:: Example:

   The following example creates a ConcentratedPlasticity integration with plastic hinge sections **1** and **2** at ends I and J, and elastic section **3** along the element.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            beamIntegration ConcentratedPlasticity 1 1 2 3

      .. tab:: Python

         .. code-block:: python

            ops.beamIntegration('ConcentratedPlasticity', 1, 1, 2, 3)

Code Developed (2023) by: |silvia| and |mhs|
