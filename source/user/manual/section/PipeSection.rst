.. _PipeSection:

Pipe Section
************

.. tabs::

   .. tab:: Tcl

      Not available in the Tcl interpreter.

   .. tab:: Python

      .. code-block:: python

         ops.section('Pipe', secTag, do, t, <'-alphaV', alphaV>, <'-defaultAlphaV'>, <'-rho', rho>)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $secTag, |integer|, unique section tag
   do, |float|, outside diameter
   t, |float|, wall thickness
   alphaV, |float|, "shear shape factor (optional: default = no shear deformation)"
   '-defaultAlphaV', |string|, "use the shear shape factor of a thin-walled circular tube (see below) (optional)"
   rho, |float|, "mass per unit length, used only as the dynamic mass (optional: default = 0.0)"


.. rubric:: Discussion

This command is used to construct a section for circular pipes, used by the elastic pipe and curved pipe elements. With **-defaultAlphaV**, the shear shape factor is

.. math::

   \alpha_V = \frac{4}{3} \frac{r_o^3 - r_i^3}{(r_o^2 + r_i^2)(r_o - r_i)}, \qquad r_o = d_o/2, \quad r_i = r_o - t

If neither **-alphaV** nor **-defaultAlphaV** is given, shear deformation is ignored. If both are given, the last one applies.

.. note::

   #. Available in the Python interpreter only.
   #. **rho** does not apply gravity loads; apply them with the eleLoad command.

.. admonition:: Example:

   The following example defines a pipe with an outside diameter of **10.0** and a wall thickness of **0.5**, with the default shear shape factor.

   .. code-block:: python

      ops.section('Pipe', 1, 10.0, 0.5, '-defaultAlphaV')

Code Developed by: |zhuminjie|
