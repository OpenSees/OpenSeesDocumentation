.. _elasticBeamColumn:

Elastic Beam Column Element
^^^^^^^^^^^^^^^^^^^^^^^^^^^

This command is used to construct an elasticBeamColumn element object. The arguments for the construction of an elastic beam-column element depend on the dimension of the problem, ndm:

.. tabs::

   .. tab:: Tcl

      For a two-dimensional problem:

      .. function:: element elasticBeamColumn $eleTag $iNode $jNode $A $E $Iz <$G $Av> $transfTag <-release $relcode> <-mass $massDens> <-cMass> <-damp $dampTag>

      .. function:: element elasticBeamColumn $eleTag $iNode $jNode $secTag $transfTag <-release $relcode> <-mass $massDens> <-cMass> <-damp $dampTag>

      For a three-dimensional problem:

      .. function:: element elasticBeamColumn $eleTag $iNode $jNode $A $E $G $J $Iy $Iz <$Avy $Avz> $transfTag <-releasez $relcode> <-releasey $relcode> <-mass $massDens> <-cMass> <-damp $dampTag>

      .. function:: element elasticBeamColumn $eleTag $iNode $jNode $secTag $transfTag <-releasez $relcode> <-releasey $relcode> <-mass $massDens> <-cMass> <-damp $dampTag>

   .. tab:: Python

      For a two-dimensional problem:

      .. code-block:: python

         ops.element('elasticBeamColumn', eleTag, iNode, jNode, A, E, Iz, <G, Av>, transfTag, <'-release', relcode>, <'-mass', massDens>, <'-cMass'>, <'-damp', dampTag>)

      .. code-block:: python

         ops.element('elasticBeamColumn', eleTag, iNode, jNode, secTag, transfTag, <'-release', relcode>, <'-mass', massDens>, <'-cMass'>, <'-damp', dampTag>)

      For a three-dimensional problem:

      .. code-block:: python

         ops.element('elasticBeamColumn', eleTag, iNode, jNode, A, E, G, J, Iy, Iz, <Avy, Avz>, transfTag, <'-releasez', relcode>, <'-releasey', relcode>, <'-mass', massDens>, <'-cMass'>, <'-damp', dampTag>)

      .. code-block:: python

         ops.element('elasticBeamColumn', eleTag, iNode, jNode, secTag, transfTag, <'-releasez', relcode>, <'-releasey', relcode>, <'-mass', massDens>, <'-cMass'>, <'-damp', dampTag>)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   "$eleTag",       "|integer|", "Unique element object tag"
   "$iNode $jNode", "|integer|", "End node tags"
   "$A",            "|float|",   "Cross-sectional area of element"
   "$E",            "|float|",   "Young's Modulus"
   "$G",            "|float|",   "Shear Modulus (required in 3D; in 2D only given together with $Av)"
   "$J",            "|float|",   "Torsional moment of inertia of cross section"
   "$Iz",           "|float|",   "Second moment of area about the local z-axis"
   "$Iy",           "|float|",   "Second moment of area about the local y-axis"
   "$Av",           "|float|",   "2D only: shear area for local y direction (optional; if given with $G, shear deformations are included)"
   "$Avy $Avz",     "|float|",   "3D only: shear areas for local y and z directions (optional; shear deformations are included)"
   "$secTag",       "|integer|", "Identifier for previously-defined section object"
   "$transfTag",    "|integer|", "Identifier for previously-defined coordinate-transformation object"
   "$relcode",      "|integer|", "Code for moment releases (0=no release, 1=release at end I, 2=release at end J, 3=release at both ends (optional, default = 0)"
   "$massDens",     "|float|",   "Element mass per unit length (optional: default = 0.0)"
   "-cMass",        "|string|",  "To form consistent mass matrix (optional)"
   "$dampTag",      "|integer|", "Identifier for previously-defined damping object (optional)"

.. note::

   1. If the shear area arguments are provided (and $G > 0), the element stiffness includes shear deformations (Timoshenko beam). If they are omitted, shear deformations are ignored (Euler-Bernoulli beam).
   2. When a section is used, $G and the shear areas are taken from the section, if the section provides shear stiffness.
   3. The 2D form with shear area must have exactly the five values $A $E $Iz $G $Av. The parser uses the number of arguments to determine which form is used.

.. note::

   The valid queries to an elastic beam-column element when creating an ElementRecorder object are 'force'.


.. admonition:: Example 

   The following example constructs an elastic element with tag **1** between nodes **2** and **4** with an area of **5.5**, E of **100.0** and an Iz of **1e6** which uses the geometric transformation object with a tag of **9**

   1. **Tcl Code**

   .. code-block:: tcl

      element elasticBeamColumn 1 2 4 5.5 100.0 1e6 9; 

   2. **Python Code**

   .. code-block:: python

      element('elasticBeamColumn',1,2,4,5.5,100.0, 1.0e6, 9)

Code developed by: |fmk|


