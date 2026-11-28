.. _SSPquad:

SSPquad Element
^^^^^^^^^^^^^^^

This command is used to construct a SSPquad element object. The SSPquad element is a four-node quadrilateral element using physically stabilized single-point integration (SSP --> Stabilized Single Point). The stabilization incorporates an assumed strain field in which the volumetric dilation and the shear strain associated with the hourglass modes are zero, resulting in an element which is free from volumetric and shear locking. The elimination of shear locking results in greater coarse mesh accuracy in bending dominated problems, and the elimination of volumetric locking improves accuracy in nearly-incompressible problems. Analysis times are generally faster than corresponding full integration elements. The formulation for this element is identical to the solid phase portion of the :ref:`SSPquadUP` element as described by [McGannEtAl2012]_.

.. tabs::

   .. tab:: Tcl

      .. function:: element SSPquad $eleTag $iNode $jNode $kNode $lNode $matTag $type $thick <$b1 $b2>

   .. tab:: Python

      .. code-block:: python

         ops.element('SSPquad', eleTag, iNode, jNode, kNode, lNode, matTag, type, thick, <b1, b2>)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $eleTag, |integer|, unique element object tag
   $iNode $jNode $kNode $lNode, 4 |integer|, the four nodes defining the element in counterclockwise order
   $matTag, |integer|, tag of a previously defined nDMaterial
   $type, |string|, "material behavior, either ``PlaneStrain`` or ``PlaneStress``"
   $thick, |float|, thickness of the element in the out-of-plane direction
   $b1 $b2, |float|, constant body forces in the global x- and y-directions (optional: default = 0.0)

.. figure:: quad.png
   :align: center
   :figclass: align-center

   SSPquad Element Node Numbering

.. note::

   #. This element can only be defined after a :ref:`model` command with ``-ndm 2 -ndf 2``.

   #. Valid queries to the SSPquad element when creating an :ref:`elementRecorder` are ``stress2D3`` and ``strain2D3``, which return the three in-plane components, plus those of the nDMaterial object assigned to the element (e.g., ``stress``, ``strain``). Material response is recorded at the single integration point located in the center of the element.

   #. If an ``eleLoad -type -selfWeight $xFactor $yFactor`` is applied to the element in a load pattern, the body forces are taken as ``$b1`` and ``$b2`` scaled by these factors and the load factor. Otherwise ``$b1`` and ``$b2`` are applied at all times.

   #. The SSPquad element has no parameters of its own. Parameter names given to the ``parameter`` command are passed on to the nDMaterial.

   #. The SSPquad element was designed with intentions of duplicating the functionality of the :ref:`quad` element. If an example is found where the SSPquad element cannot do something that works for the Quad element, e.g., material updating, please contact the developers listed below so the bug can be fixed.

.. admonition:: Example

   SSPquad element definition with element tag 1, nodes 1, 2, 3, and 4, material tag 1, plane strain conditions, unit thickness, horizontal body force of zero, and vertical body force of -10.0. Recorders are created for the element stress and strain (note the difference from the Quad element).

   1. **Tcl Code**

   .. code-block:: tcl

      element SSPquad 1  1 2 3 4  1 PlaneStrain 1.0 0.0 -10.0

      recorder Element -eleRange 1 $numElem -time -file stress.out stress
      recorder Element -eleRange 1 $numElem -time -file strain.out strain

   2. **Python Code**

   .. code-block:: python

      ops.element('SSPquad', 1, 1, 2, 3, 4, 1, 'PlaneStrain', 1.0, 0.0, -10.0)

      ops.recorder('Element', '-eleRange', 1, numElem, '-time', '-file', 'stress.out', 'stress')
      ops.recorder('Element', '-eleRange', 1, numElem, '-time', '-file', 'strain.out', 'strain')

.. admonition:: Cantilever Beam Example

   The input file shown below creates a cantilever beam subject to a parabolic shear stress distribution at the free end. The beam is modeled with only one element over the height to test the coarse-mesh accuracy of the designated quadrilateral element. Anti-symmetry conditions hold, so only the top half of the beam is modeled.

   Try running this with the SSPquad element and the Quad element. Compare the results to each other and to the beam solution to see shear locking in action. Volumetric locking in the Quad element can be observed by increasing Poisson's ratio to 0.49.

   .. literalinclude:: SSPquadExample.tcl
      :language: tcl

Code Developed by: |chris|, |pedro|, |peter| at University of Washington.

.. [McGannEtAl2012] McGann, C. R., Arduino, P., and Mackenzie-Helnwein, P. (2012). "Stabilized single-point 4-node quadrilateral element for dynamic analysis of fluid saturated porous media." Acta Geotechnica, 7(4), 297-311.
