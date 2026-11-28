:orphan:

.. warning::

   **DISABLED:** because of known issues and unreliable results, this material has been temporarily removed from the compiled versions of OpenSees (Tcl and Python). The command prints a message and fails. The source code remains available. This page is kept for reference, and is not linked from the :ref:`uniaxialMaterial` page.

.. _RambergOsgoodSteel:

RambergOsgoodSteel Material
***************************

.. tabs::

   .. tab:: Tcl

      .. function:: uniaxialMaterial RambergOsgoodSteel $matTag $fy $E0 $a $n

   .. tab:: Python

      .. code-block:: python

         ops.uniaxialMaterial('RambergOsgoodSteel', matTag, fy, E0, a, n)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $matTag, |integer|, unique uniaxial material tag
   $fy, |float|, yield strength
   $E0, |float|, initial elastic tangent
   $a, |float|, "yield offset; commonly 0.002"
   $n, |float|, "parameter controlling the transition from elastic to plastic and the hardening; increasing n lowers the hardening. Commonly 5 or more"


.. rubric:: Discussion

This command is used to construct a RambergOsgoodSteel material, based on the Ramberg-Osgood equation [1]_ for structural steel [2]_, in which the strain is the sum of an elastic and a plastic part:

.. math::

   \varepsilon = \frac{\sigma}{E_0} + a \left( \frac{\sigma}{f_y} \right)^n

.. figure:: figures/RambergOsgoodSteel/RambergOsgoodSteel02.png
   :align: center
   :width: 60%

   Stress-strain curve of the Ramberg-Osgood equation: the strain at yield is the sum of the elastic and plastic components

.. figure:: figures/RambergOsgoodSteel/RambergOsgoodSteel01.png
   :align: center
   :width: 60%

   Hysteretic behavior of the RambergOsgoodSteel material

.. admonition:: Example:

   The following example shows the command, for a steel with a yield strength of **60.0** and a modulus of **29000.0**, in ksi units.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            uniaxialMaterial RambergOsgoodSteel 1 60.0 29000.0 0.002 10.0

      .. tab:: Python

         .. code-block:: python

            ops.uniaxialMaterial('RambergOsgoodSteel', 1, 60.0, 29000.0, 0.002, 10.0)

.. [1] Ramberg, W. and Osgood, W.R. "Description of Stress-Strain Curves by Three Parameters", Technical Note No. 902, NACA, Washington DC, 1943.
.. [2] Bruneau, M., Uang, C.-M. and Whittaker, A. "Ductile Design of Steel Structures", McGraw-Hill, 1997.

Code Developed by: Reza Rahimi and Reza Sepasdar, Dalhousie University, and Mohammad Reza Banan, Shiraz University
