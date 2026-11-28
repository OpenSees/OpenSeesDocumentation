.. _PipeMaterial:

Pipe Material
^^^^^^^^^^^^^

This command constructs a temperature-dependent elastic material for the :ref:`Pipe and CurvedPipe elements <PipeElement>`.

.. tabs::

   .. tab:: Tcl

      Not available in the Tcl interpreter.

   .. tab:: Python

      .. code-block:: python

         ops.uniaxialMaterial('Pipe', matTag, nt, T1, E1, xnu1, alpT1, <T2, E2, xnu2, alpT2, ...>)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   matTag, |integer|, unique material tag
   nt, |integer|, number of temperature points
   Ti, |float|, "temperature of point i; the temperatures must be in ascending order"
   Ei, |float|, "Young's modulus at temperature Ti (> 0)"
   xnui, |float|, "Poisson's ratio at temperature Ti (> 0)"
   alpTi, |float|, "thermal expansion coefficient at temperature Ti (> 0)"

.. rubric:: Discussion

The material is defined at **nt** temperature points. The properties used by a pipe element are interpolated at the average temperature of the element. With two or more points, the points must cover the range of the average temperatures expected in the elements.

The material is used only by the pipe elements, which take the elastic modulus, Poisson's ratio and thermal expansion coefficient from it; it is not a general uniaxial material.

.. admonition:: Example

   The following example defines a steel pipe material with properties at **20** and **300** degrees.

   .. code-block:: python

      ops.uniaxialMaterial('Pipe', 1, 2, 20.0, 29000.0, 0.3, 6.5e-6, 300.0, 27000.0, 0.3, 7.3e-6)

Code Developed by: Minjie Zhu
