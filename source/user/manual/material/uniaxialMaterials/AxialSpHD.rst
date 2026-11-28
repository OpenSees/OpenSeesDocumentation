.. _AxialSpHD:

AxialSpHD Material
******************

.. tabs::

   .. tab:: Tcl

      .. function:: uniaxialMaterial AxialSpHD $matTag $sce $fty $fcy <$bte $bty $bth $bcy $fcr $ath>

   .. tab:: Python

      .. code-block:: python

         ops.uniaxialMaterial('AxialSpHD', matTag, sce, fty, fcy, <bte, bty, bth, bcy, fcr, ath>)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $matTag, |integer|, unique uniaxial material tag
   $sce, |float|, compressive modulus
   $fty $fcy, |float|, yield stress in tension and in compression (see note 1)
   $bte $bty $bth $bcy, |float|, "reduction rates for the tensile elastic range, tensile yielding, tensile hardening and compressive yielding (optional: default = 1.0; see note 1)"
   $fcr, |float|, "target point stress (optional: default = 0.0; see note 1)"
   $ath, |float|, "ratio of the hardening strain to the yield strain (optional: default = 1.0; see note 1)"


.. rubric:: Discussion

This command is used to construct an AxialSpHD material, which produces the axial stress-strain curve of elastomeric bearings, including hardening in tension. It extends the :ref:`AxialSp <AxialSp>` material.

.. figure:: figures/AxialSpHD/AxialSpHD_note1.png
   :align: center
   :width: 40%

   Parameters of the AxialSpHD material

.. figure:: figures/AxialSpHD/AxialSpHD_note2.png
   :align: center
   :width: 40%

   Target point stress $fcr

.. figure:: figures/AxialSpHD/AxialSpHD_StressStrain.png
   :align: center
   :width: 45%

   Stress-strain response of the AxialSpHD material


.. note::

   #. The parameters must satisfy: :math:`f_{cy} < 0 < f_{ty}`, :math:`0 \le b_{ty} < b_{th} < b_{te} \le 1`, :math:`0 \le b_{cy} \le 1`, :math:`f_{cy} \le f_{cr} \le 0`, and :math:`a_{th} \ge 1`.

.. admonition:: Example:

   The following example defines an AxialSpHD material, in N and m units.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            uniaxialMaterial AxialSpHD 1 1.0e9 1.0e6 -1.0e8 0.5 0.1 0.3 0.2 -3.0e7 2.0

      .. tab:: Python

         .. code-block:: python

            ops.uniaxialMaterial('AxialSpHD', 1, 1.0e9, 1.0e6, -1.0e8, 0.5, 0.1, 0.3, 0.2, -3.0e7, 2.0)

Code Developed by: Masaru Kikuchi
