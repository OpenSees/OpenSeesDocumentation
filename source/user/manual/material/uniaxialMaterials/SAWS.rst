.. _SAWS:

SAWS Material
*************

.. tabs::

   .. tab:: Tcl

      .. function:: uniaxialMaterial SAWS $matTag $F0 $FI $DU $S0 $R1 $R2 $R3 $R4 $alpha $beta

   .. tab:: Python

      .. code-block:: python

         ops.uniaxialMaterial('SAWS', matTag, F0, FI, DU, S0, R1, R2, R3, R4, alpha, beta)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $matTag, |integer|, unique uniaxial material tag
   $F0, |float|, "intercept strength of the asymptotic line to the envelope curve, F0 > FI > 0"
   $FI, |float|, "intercept strength of the pinching branch of the hysteretic curve, FI > 0"
   $DU, |float|, "displacement at the ultimate load, DU > 0"
   $S0, |float|, "initial stiffness, S0 > 0"
   $R1, |float|, "stiffness ratio of the asymptotic line to the envelope curve, whose slope is R1 S0 (0 < R1 < 1)"
   $R2, |float|, "stiffness ratio of the descending branch of the envelope curve, whose slope is R2 S0 (R2 < 0)"
   $R3, |float|, "stiffness ratio of the unloading branch off the envelope curve, whose slope is R3 S0 (typically R3 >= 1)"
   $R4, |float|, "stiffness ratio of the pinching branch, whose slope is R4 S0 (R4 > 0)"
   $alpha, |float|, "stiffness degradation parameter, alpha > 0"
   $beta, |float|, "stiffness degradation parameter, beta > 0"


.. rubric:: Discussion

This command is used to construct a SAWS material, the one-dimensional hysteretic model of wood shear walls developed as part of the CUREE-Caltech woodframe project, from the SAWS program of Folz and Filiatrault [1]_.

.. figure:: figures/SAWS/FolzFigure.gif
   :align: center
   :width: 60%

   Parameters of the SAWS hysteretic model (Folz and Filiatrault)

.. figure:: figures/SAWS/TestHysteresis.jpg
   :align: center
   :width: 80%

   Example hysteresis


.. note::

   #. **SAWSMaterial** is another name for this material.

.. admonition:: Example:

   The following example defines a SAWS material for a wood shear wall, in kN and mm units.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            uniaxialMaterial SAWS 1 20.0 3.0 50.0 1.5 0.05 -0.03 1.0 0.02 0.8 1.1

      .. tab:: Python

         .. code-block:: python

            ops.uniaxialMaterial('SAWS', 1, 20.0, 3.0, 50.0, 1.5, 0.05, -0.03, 1.0, 0.02, 0.8, 1.1)

.. [1] Folz, B. and Filiatrault, A. "SAWS - Version 1.0, A Computer Program for the Seismic Analysis of Woodframe Structures", Structural Systems Research Project Report SSRP-2001/09, University of California, San Diego, 2001.

Code Developed by: Patxi Uriz, Exponent (converted from the FORTRAN code of Bryan Folz)
