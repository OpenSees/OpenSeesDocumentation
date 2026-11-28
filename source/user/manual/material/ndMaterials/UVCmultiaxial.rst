.. _UVCmultiaxial:

UVCmultiaxial and UVCplanestress Materials
******************************************

.. tabs::

   .. tab:: Tcl

      .. function:: nDMaterial UVCmultiaxial $matTag $E $nu $fy $QInf $b $DInf $a $N $C1 $gamma1 <$C2 $gamma2 ... $C8 $gamma8>

      .. function:: nDMaterial UVCplanestress $matTag $E $nu $fy $QInf $b $DInf $a $N $C1 $gamma1 <$C2 $gamma2 ... $C8 $gamma8>

   .. tab:: Python

      .. code-block:: python

         ops.nDMaterial('UVCmultiaxial', matTag, E, nu, fy, QInf, b, DInf, a, N, C1, gamma1, ...)
         ops.nDMaterial('UVCplanestress', matTag, E, nu, fy, QInf, b, DInf, a, N, C1, gamma1, ...)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $matTag, |integer|, unique nD material tag
   $E, |float|, elastic modulus
   $nu, |float|, Poisson ratio
   $fy $QInf $b $DInf $a $N $C1 $gamma1 ..., |float|, "as for the :ref:`UVCuniaxial <UVCUniaxial>` material"


.. rubric:: Discussion

These commands are used to construct the multiaxial (three-dimensional) and plane stress versions of the Updated Voce-Chaboche (UVC) model [1]_, with the same hardening rules as the :ref:`UVCuniaxial <UVCUniaxial>` material. UVCmultiaxial is for solid elements, and UVCplanestress for plane stress elements and plate and shell sections. Calibrated parameters for structural steels are given on the UVCuniaxial page.

.. note::

   #. Set :math:`D_\infty = 0` to neglect the update of the model.

.. admonition:: Example:

   The following example defines both materials for an A992 Gr. 50 flange, in MPa.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            nDMaterial UVCmultiaxial 1 191020.0 0.3 373.72 141.47 15.20 135.95 211.16 2 25621.0 235.12 942.18 3.16
            nDMaterial UVCplanestress 2 191020.0 0.3 373.72 141.47 15.20 135.95 211.16 2 25621.0 235.12 942.18 3.16

      .. tab:: Python

         .. code-block:: python

            ops.nDMaterial('UVCmultiaxial', 1, 191020.0, 0.3, 373.72, 141.47, 15.20, 135.95, 211.16, 2, 25621.0, 235.12, 942.18, 3.16)
            ops.nDMaterial('UVCplanestress', 2, 191020.0, 0.3, 373.72, 141.47, 15.20, 135.95, 211.16, 2, 25621.0, 235.12, 942.18, 3.16)

.. [1] Hartloper, A.R., de Castro e Sousa, A. and Lignos, D.G. "Constitutive Modeling of Structural Steels: Nonlinear Isotropic/Kinematic Hardening Material Model and its Calibration", Journal of Structural Engineering, ASCE, doi:10.1061/(ASCE)ST.1943-541X.0002964.

Code Developed by: Alex Hartloper, EPFL
