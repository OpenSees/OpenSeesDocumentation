.. _numbererPlain:

Plain Numberer
**************

.. tabs::

   .. tab:: Tcl

      .. function:: numberer Plain

   .. tab:: Python

      .. code-block:: python

         ops.numberer('Plain')


.. rubric:: Discussion

This command is used to construct a Plain degree-of-freedom numberer. It numbers the equations in the order in which the domain gives it the nodes, with the degrees-of-freedom of each node numbered one after the other. The numbering therefore depends on how the nodes were numbered and created.

.. note::

   #. For small models, and for the sparse systems that reorder the equations themselves, e.g. **Umfpack**, **SuperLU** and **SparseSYM**, the numbering makes little difference, and the Plain numberer is fine.
   #. For large models solved with a banded or profile system, e.g. **BandGeneral**, **BandSPD** or **ProfileSPD**, the numbering has a large effect on the memory needed and the time to solve, and the Plain numberer is a poor choice unless the nodes were numbered carefully. Use :ref:`numbererRCM` instead.

.. admonition:: Example:

   The following example creates a Plain numberer.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            numberer Plain

      .. tab:: Python

         .. code-block:: python

            ops.numberer('Plain')

Code Developed by: |fmk|
