.. _NDFiberSection:

NDFiber Section
***************

.. tabs::

   .. tab:: Tcl

      .. function:: section NDFiber $secTag <-alpha $alpha> <-noCentroid> { fiber ... patch ... layer ... }

   .. tab:: Python

      .. code-block:: python

         ops.section('NDFiber', secTag, <'-alpha', alpha>, <'-noCentroid'>)
         ops.fiber(...)
         ops.patch(...)
         ops.layer(...)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $secTag, |integer|, unique section tag
   -alpha $alpha, |float|, "shear shape factor (optional: default = 1.0; also -shape). In Tcl, from versions after 3.8.0"
   -noCentroid, |string|, "do not compute the centroid: the fibers are located with respect to the origin of the y-z coordinates (optional)"
   $fiberCommands, |list|, "fiber, patch and layer commands, with nD materials (Tcl: in braces after the section command)"


.. rubric:: Discussion

This command is used to construct a fiber section in which each fiber uses an nD material, in a beam-fiber stress state. Unlike the :ref:`Fiber <FiberSection>` section, with uniaxial materials and Euler-Bernoulli theory, the NDFiber section captures **axial-shear** interaction in 2D, and **axial-shear-torsion** interaction in 3D. The fibers are defined with the :ref:`fiber <fiberCommand>`, :ref:`patch <patchCommand>` and :ref:`layer <layerCommand>` commands, as for a Fiber section.

.. note::

   #. **Beam-fiber materials:** **J2BeamFiber** and **ElasticIsotropicBeamFiber** are nD materials formulated directly for the beam-fiber stress state, and are the usual choice for steel or other J2 fibers.
   #. **General nD materials:** a three-dimensional nD material can also be used. OpenSees then uses its **BeamFiber2d** (2D) or **BeamFiber** (3D) form, obtained by wrapping it with **BeamFiberMaterial2d** or **BeamFiberMaterial**, which condenses it to the beam-fiber stress state. This can be expensive for complicated constitutive models.
   #. Use **section NDFiberWarping** instead when warping is required in 2D models.
   #. In 3D, the torsional response comes from the shear stresses of the nD materials, and no **-GJ** or **-torsion** is needed. In Tcl versions up to 3.8.0, a 3D NDFiber section fails without one of them; give e.g. ``-GJ 1.0``, which is not used.
   #. Further discussion and verification examples are in `Fibers of Higher Dimensions <https://openseesdigital.com/2020/11/18/fibers-of-higher-dimensions/>`_ on OpenSees Digital.

.. admonition:: Example:

   The following example defines a 3D NDFiber section for a hollow steel tube, with a J2BeamFiber material and a circular patch.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            nDMaterial J2BeamFiber 1 29000.0 0.3 60.0 0.0 145.73
            section NDFiber 1 {
                patch circ 1 8 4 0.0 0.0 2.25 2.50 0.0 360.0
            }

      .. tab:: Python

         .. code-block:: python

            ops.nDMaterial('J2BeamFiber', 1, 29000.0, 0.3, 60.0, 0.0, 145.73)
            ops.section('NDFiber', 1)
            ops.patch('circ', 1, 8, 4, 0.0, 0.0, 2.25, 2.50, 0.0, 360.0)

Code Developed by: |mhs|
