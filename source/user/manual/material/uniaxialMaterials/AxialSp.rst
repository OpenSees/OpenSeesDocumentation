.. _AxialSp:

AxialSp Material
****************

.. tabs::

   .. tab:: Tcl

      .. function:: uniaxialMaterial AxialSp $matTag $sce $fty $fcy <$bte $bty $bcy $fcr>

   .. tab:: Python

      .. code-block:: python

         ops.uniaxialMaterial('AxialSp', matTag, sce, fty, fcy, <bte, bty, bcy, fcr>)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $matTag, |integer|, unique uniaxial material tag
   $sce, |float|, compressive modulus
   $fty $fcy, |float|, yield stress in tension and in compression (see note 1)
   $bte $bty $bcy, |float|, "reduction rates for the tensile elastic range, tensile yielding and compressive yielding (optional: default = 0.0; see note 1)"
   $fcr, |float|, "target point stress (optional: default = 0.0; see note 1)"


.. rubric:: Discussion

This command is used to construct an AxialSp material, which produces the axial stress-strain curve of elastomeric bearings.

.. figure:: figures/AxialSp/AxialSp_note1.png
   :align: center
   :width: 40%

   Parameters of the AxialSp material

.. figure:: figures/AxialSp/AxialSp_note2.png
   :align: center
   :width: 40%

   Target point stress $fcr

.. figure:: figures/AxialSp/AxialSp_StressStrain.png
   :align: center
   :width: 45%

   Stress-strain response of the AxialSp material


.. note::

   #. The parameters must satisfy: :math:`f_{cy} < 0 < f_{ty}`, :math:`0 \le b_{ty} < b_{te} \le 1`, :math:`0 \le b_{cy} \le 1`, and :math:`f_{cy} \le f_{cr} \le 0`.

.. admonition:: Example:

   The following example defines an AxialSp material, in N and m units.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            uniaxialMaterial AxialSp 1 1.0e9 1.0e6 -1.0e8 0.5 0.1 0.2 -3.0e7

      .. tab:: Python

         .. code-block:: python

            ops.uniaxialMaterial('AxialSp', 1, 1.0e9, 1.0e6, -1.0e8, 0.5, 0.1, 0.2, -3.0e7)

Code Developed by: Masaru Kikuchi
