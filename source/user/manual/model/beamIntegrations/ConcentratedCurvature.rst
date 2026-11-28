.. _ConcentratedCurvature:

ConcentratedCurvature Integration
*********************************

.. tabs::

   .. tab:: Tcl

      .. function:: beamIntegration ConcentratedCurvature $tag $secTagI $lpI $secTagJ $lpJ $secTagE

   .. tab:: Python

      .. code-block:: python

         ops.beamIntegration('ConcentratedCurvature', tag, secTagI, lpI, secTagJ, lpJ, secTagE)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $tag, |integer|, unique beam integration tag
   $secTagI, |integer|, "tag of the section for the plastic hinge at end I (see note 1)"
   $lpI, |float|, length of the plastic hinge at end I
   $secTagJ, |integer|, "tag of the section for the plastic hinge at end J (see note 1)"
   $lpJ, |float|, length of the plastic hinge at end J
   $secTagE, |integer|, "tag of the elastic section for the element length (see note 2)"


.. rubric:: Discussion

This command is used to construct a ConcentratedCurvature beamIntegration object. It places one integration point at each end of the element, representing the plastic hinge, and three elastic-curvature integration points along the elastic segment.

.. note::

   #. The plastic hinge deformations are assumed constant over the hinge lengths, :math:`l_{pI}` and :math:`l_{pJ}`, but located at the element ends. Bending must be defined in terms of bending moment vs curvature, and axial response in terms of axial force vs axial strain, etc. All the deformations must be represented by the section, and a fiber section may be used.
   #. Use an elastic section, which defines the elastic moment-curvature and force-strain response.

.. admonition:: Example:

   The following example creates a ConcentratedCurvature integration with hinge section **1** and a hinge length of **10.0** at both ends, and elastic section **2** along the element.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            beamIntegration ConcentratedCurvature 1 1 10.0 1 10.0 2

      .. tab:: Python

         .. code-block:: python

            ops.beamIntegration('ConcentratedCurvature', 1, 1, 10.0, 1, 10.0, 2)

Code Developed (2023) by: |silvia| and |mhs|
