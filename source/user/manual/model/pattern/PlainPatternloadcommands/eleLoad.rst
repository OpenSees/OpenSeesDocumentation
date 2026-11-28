.. _eleLoad:

eleLoad Command
***************

This command is used to construct ElementalLoad objects, loads that act along or within elements, and add them to the enclosing load pattern. One load is created for each element listed.

.. tabs::

   .. tab:: Tcl

      .. function:: eleLoad -ele $eleTag1 <$eleTag2 ...> -type $loadType $arg1 $arg2 ...

      or, for a range of element tags:

      .. function:: eleLoad -range $eleTag1 $eleTag2 -type $loadType $arg1 $arg2 ...

   .. tab:: Python

      .. code-block:: python

         ops.eleLoad('-ele', *eleTags, '-type', loadType, *args)

         # or, for a range of element tags
         ops.eleLoad('-range', eleTag1, eleTag2, '-type', loadType, *args)

The load types and their arguments are:

.. tabs::

   .. tab:: Tcl

      .. code-block:: tcl

         # beam-column elements, 2d (ndm = 2)
         -type -beamUniform $Wy <$Wx <$aOverL $bOverL <$Wyb $Wxb>>>
         -type -beamPoint   $Py $xL <$Px>

         # beam-column elements, 3d (ndm = 3)
         -type -beamUniform $Wy $Wz <$Wx <$aOverL $bOverL <$Wyb $Wzb $Wxb>>>
         -type -beamPoint   $Py $Pz $xL <$Px>

         # continuum and shell elements
         -type -selfWeight $xFactor $yFactor <$zFactor>

   .. tab:: Python

      .. code-block:: python

         # beam-column elements, 2d (ndm = 2)
         '-type', '-beamUniform', Wy, Wx, aOverL, bOverL, Wyb, Wxb
         '-type', '-beamPoint',   Py, xL, Px

         # beam-column elements, 3d (ndm = 3)
         '-type', '-beamUniform', Wy, Wz, Wx, aOverL, bOverL, Wyb, Wzb, Wxb
         '-type', '-beamPoint',   Py, Pz, xL, Px

         # continuum and shell elements
         '-type', '-selfWeight', xFactor, yFactor, zFactor

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $eleTag1 $eleTag2 ..., |listInt|, tags of previously defined elements
   $Wy $Wz $Wx, |float|, "(-beamUniform) distributed load in the local y, z and x directions, per unit length (Wx and Wz optional, default = 0.0)"
   $aOverL $bOverL, |float|, "(-beamUniform) start and end of the loaded segment, as fractions of the element length (optional: default = 0.0 and 1.0, the full length)"
   $Wyb $Wzb $Wxb, |float|, "(-beamUniform) load at the end of the segment, for a load that varies linearly along it (optional: default = Wy, Wz and Wx, a uniform load)"
   $Py $Pz $Px, |float|, "(-beamPoint) point load in the local y, z and x directions (Px optional, default = 0.0)"
   $xL, |float|, "(-beamPoint) location of the point load, as a fraction of the element length from node I"
   $xFactor $yFactor $zFactor, |float|, "(-selfWeight) factors applied to the element's body forces in the global x, y and z directions (zFactor optional, default = 0.0)"

.. note::

   #. The load values are **reference** values. The load actually applied at time :math:`t` is the reference value times the load factor :math:`\lambda(t)` from the pattern's :ref:`timeSeries`.
   #. The beam loads are in the **local** coordinate system of the element, defined by its geometric transformation (see :ref:`geomTransf`). The local x axis runs from node I to node J.
   #. With **-beamUniform**, giving only **Wy** (and **Wx**, and in 3d **Wz**) creates a uniform load over the whole element. Giving **aOverL** and **bOverL** loads only that segment. Also giving the end values (**Wyb** ...) makes the load vary linearly along the segment, e.g. a triangular or trapezoidal load. A load over the whole element that varies linearly is given with **aOverL** = 0.0 and **bOverL** = 1.0. However, in Tcl for 3d models the end values are then ignored and a uniform load is applied; use a **bOverL** slightly less than 1.0, e.g. 0.9999999999, to get the varying load.
   #. **-selfWeight** applies the body forces given when the element was created (e.g. the **b1 b2** arguments of a quad element), multiplied by the factors. It is supported by the continuum (quad, brick, tetrahedral, u-p) elements and some shell elements.
   #. In Python the load type may also be given without the leading dash, e.g. ``'beamUniform'``.
   #. Other load types exist for specific elements, e.g. **-beamThermal** and **-shellThermal** for thermal loads, **-surfaceLoad** and **-BrickW**, and, in Python, **-beamUniformMoment**. See the documentation of the elements that use them.

.. warning::

   At the moment, eleLoads do not work with 3d beam-column elements if the Corotational geometric transformation is used.

.. admonition:: Example:

   The following example, for a 2d model, applies a uniform load of **-200.0** per unit length (in the local y direction) to element **3**, and a trapezoidal load to element **4** that acts between **0.2** and **0.8** of its length, varying from **-0.5** to **-1.0** per unit length.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            set W 4000.0
            set width 20.0
            timeSeries Linear 1
            pattern Plain 1 1 {
                eleLoad -ele 3 -type -beamUniform [expr -$W/$width]
                eleLoad -ele 4 -type -beamUniform -0.5 0.0 0.2 0.8 -1.0 0.0
            }

      .. tab:: Python

         .. code-block:: python

            W = 4000.0
            width = 20.0
            ops.timeSeries('Linear', 1)
            ops.pattern('Plain', 1, 1)
            ops.eleLoad('-ele', 3, '-type', '-beamUniform', -W/width)
            ops.eleLoad('-ele', 4, '-type', '-beamUniform', -0.5, 0.0, 0.2, 0.8, -1.0, 0.0)

Code Developed by: |fmk|
