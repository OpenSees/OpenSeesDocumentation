.. _SectionAggregator:

Aggregator Section
******************

.. tabs::

   .. tab:: Tcl

      .. function:: section Aggregator $secTag $matTag1 $code1 $matTag2 $code2 ... <-section $baseSecTag>

   .. tab:: Python

      .. code-block:: python

         ops.section('Aggregator', secTag, matTag1, code1, matTag2, code2, ..., <'-section', baseSecTag>)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $secTag, |integer|, unique section tag
   $matTag1 $code1 ..., |list|, "pairs of uniaxial material tag and the response code it is assigned to"
   $baseSecTag, |integer|, "tag of a previously defined section, to which the uniaxial materials are added (optional)"


.. rubric:: Discussion

This command is used to construct a section by aggregating uniaxial materials, each giving the force-deformation response of one section response component, with an optional base section. The resulting response components are uncoupled from each other, but those of the base section keep their coupling. A common use is to add shear or torsion to a fiber section, whose response components are P, Mz and My.

.. figure:: figures/SectionAggregator.gif
   :align: center
   :width: 50%

   Section aggregator

The response codes are **P** (axial force), **Mz** (moment about the local z axis), **My** (moment about the local y axis), **Vy** (shear along y), **Vz** (shear along z) and **T** (torsion).

.. note::

   #. The materials relate a section force and deformation, e.g. moment and curvature, so their parameters must be given in those terms.
   #. A code cannot be given twice, including a code of the base section.
   #. **AddDeformation** is another name for this section.

.. admonition:: Example:

   The following example adds an elastic torsion material, **5**, to the fiber section **1**.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            section Aggregator 2 5 T -section 1

      .. tab:: Python

         .. code-block:: python

            ops.section('Aggregator', 2, 5, 'T', '-section', 1)

Code Developed by: |mhs|
