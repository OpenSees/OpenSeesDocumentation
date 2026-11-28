.. _Series:

Series Material (Composite)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

This command is used to construct a Series uniaxial material. It is a Composite-pattern aggregation of UniaxialMaterial objects in series: the same stress is carried by each component, and the combined strain and flexibility are determined by iterative state determination (same approach as in force-based beam elements).

.. tabs::

   .. tab:: Tcl

      .. function:: uniaxialMaterial Series $matTag $tag1 $tag2 ... $tagN <-iter $maxIter $tol>

   .. tab:: Python

      .. code-block:: python

         ops.uniaxialMaterial('Series', matTag, tag1, tag2, ..., tagN, <'-iter', maxIter, tol>)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $matTag,   |integer|,  unique material tag
   $tag1 ..., |integer|,  tags of previously-defined UniaxialMaterial objects
   $maxIter,  |integer|, (optional) maximum iterations for state determination; default 1
   $tol,      |float|,    (optional) convergence tolerance; default 1e-10

.. figure:: figures/Series/SeriesMaterial.gif
   :align: center
   :width: 60%

   Series material: the materials have the same stress, and their strains and flexibilities add

.. figure:: figures/Series/SeriesMaterialExample.gif
   :align: center
   :width: 60%

   Example: two elastic-perfectly plastic materials in series

.. note::

   #. The strain rate is not passed to the component materials, so rate-dependent response, e.g. viscous damping, of the components is ignored.

.. admonition:: Example

   1. **Tcl Code**

   .. code-block:: tcl

      uniaxialMaterial Elastic 1 100.0
      uniaxialMaterial Elastic 2 50.0
      uniaxialMaterial Series 3 1 2

   2. **Python Code**

   .. code-block:: python

      ops.uniaxialMaterial('Elastic', 1, 100.0)
      ops.uniaxialMaterial('Elastic', 2, 50.0)
      ops.uniaxialMaterial('Series', 3, 1, 2)

Code developed by: |mhs|

Images Developed by: |silvia|
