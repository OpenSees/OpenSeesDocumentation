.. _SSPbrick:

SSPbrick Element
^^^^^^^^^^^^^^^^

This command is used to construct a SSPbrick element object. The SSPbrick element is an eight-node hexahedral element using physically stabilized single-point integration (SSP --> Stabilized Single Point). The stabilization incorporates an enhanced assumed strain field, resulting in an element which is free from volumetric and shear locking. The elimination of shear locking results in greater coarse mesh accuracy in bending dominated problems, and the elimination of volumetric locking improves accuracy in nearly-incompressible problems. Analysis times are generally faster than corresponding full integration elements. The SSPbrick element is the three-dimensional counterpart of the :ref:`SSPquad` element.

.. tabs::

   .. tab:: Tcl

      .. function:: element SSPbrick $eleTag $node1 $node2 $node3 $node4 $node5 $node6 $node7 $node8 $matTag <$b1 $b2 $b3>

   .. tab:: Python

      .. code-block:: python

         ops.element('SSPbrick', eleTag, node1, node2, node3, node4, node5, node6, node7, node8, matTag, <b1, b2, b3>)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $eleTag, |integer|, unique element object tag
   $node1 .. $node8, 8 |integer|, the eight nodes defining the element (same numbering as the :ref:`stdBrick` element; see the figure below)
   $matTag, |integer|, tag of a previously defined nDMaterial
   $b1 $b2 $b3, |float|, constant body forces in the global x- y- and z-directions (optional: default = 0.0)

.. figure:: brick.png
   :align: center
   :figclass: align-center

   SSPbrick Element Node Numbering

.. note::

   #. This element can only be defined after a :ref:`model` command with ``-ndm 3 -ndf 3``.

   #. Valid queries to the SSPbrick element when creating an :ref:`elementRecorder` are ``stress3D6`` and ``strain3D6``, which return the six stress or strain components, plus those of the nDMaterial object assigned to the element (e.g., ``stress``, ``strain``). Material response is recorded at the single integration point located in the center of the element.

   #. If an ``eleLoad -type -selfWeight $xFactor $yFactor $zFactor`` is applied to the element in a load pattern, the body forces are taken as ``$b1``, ``$b2`` and ``$b3`` scaled by these factors and the load factor. Otherwise ``$b1``, ``$b2`` and ``$b3`` are applied at all times.

   #. The SSPbrick element has no parameters of its own. Parameter names given to the ``parameter`` command are passed on to the nDMaterial.

   #. The SSPbrick element was designed with intentions of duplicating the functionality of the :ref:`stdBrick` element. If an example is found where the SSPbrick element cannot do something that works for the stdBrick element, e.g., material updating, please contact the developers listed below so the bug can be fixed.

.. admonition:: Example

   SSPbrick element definition with element tag 1, nodes 1 through 8, material tag 1, x- and y-direction body forces of zero, and a z-direction body force of -10.0. Recorders are created for the element stress and strain (note the difference from the stdBrick element).

   1. **Tcl Code**

   .. code-block:: tcl

      element SSPbrick 1  1 2 3 4 5 6 7 8  1 0.0 0.0 -10.0

      recorder Element -eleRange 1 $numElem -time -file stress.out stress
      recorder Element -eleRange 1 $numElem -time -file strain.out strain

   2. **Python Code**

   .. code-block:: python

      ops.element('SSPbrick', 1, 1, 2, 3, 4, 5, 6, 7, 8, 1, 0.0, 0.0, -10.0)

      ops.recorder('Element', '-eleRange', 1, numElem, '-time', '-file', 'stress.out', 'stress')
      ops.recorder('Element', '-eleRange', 1, numElem, '-time', '-file', 'strain.out', 'strain')

Code Developed by: |chris|, |pedro|, |peter| at University of Washington.
