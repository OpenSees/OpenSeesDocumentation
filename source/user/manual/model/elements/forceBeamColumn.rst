.. _forceBeamColumn:


Force-Based Beam Column Element
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

This command is used to construct a forceBeamColumn element object, which is based on the iterative force-based formulation. A variety of numerical integration options are available for the element state determination and encompass both distributed plasticity and pla\
stic hinge integration, see :ref:`beamIntegration` options. The element if formulated in a basic system, given by its end rotations and axial deformation. The geometric transformation between this basic system and the 2d or 3d system comprisomg nodal displacements and rotations, is provided by the geometric transformation, see :ref:`geomTransf` options.  

.. note::

   Force based elements use known equilibrium along the element length to determine section forces. As a consequence, in a finite element setting the element must iterate given nodal displacements at each trial step to determine the section deformations at the integration points to cause such. For a discussion of differences between this **force** based beam column element and the **displacement** based element see `this post on portwooddigital <https://portwooddigital.com/2020/02/23/a-tale-of-two-element-formulations/>`__

.. tabs::

   .. tab:: Tcl

      .. function:: element forceBeamColumn $eleTag $iNode $jNode $transfTag $integrationTag <-iter $maxIter $tol> <-subdivide $numSub $subFac> <-mass $mass> <-damp $dampTag>

   .. tab:: Python

      .. code-block:: python

         ops.element('forceBeamColumn', eleTag, iNode, jNode, transfTag, integrationTag, <'-iter', maxIter, tol>, <'-subdivide', numSub, subFac>, <'-mass', mass>, <'-damp', dampTag>)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $eleTag, |integer|, unique element object tag
   $iNode $jNode, |integer|, end nodes
   $transfTag, |integer|, tag of a previously defined :ref:`geomTransf`
   $integrationTag, |integer|, "tag of a previously defined :ref:`beamIntegration`, which gives the integration points and their sections"
   $maxIter, |integer|, "maximum number of iterations to satisfy element compatibility (optional: default = 10)"
   $tol, |float|, "tolerance for satisfaction of element compatibility (optional: default = 1.0e-12)"
   $numSub, |integer|, "maximum number of times the deformation increment is subdivided when the element iterations fail (optional: default = 4)"
   $subFac, |float|, "factor by which the deformation increment is divided at each subdivision (optional: default = 10.0)"
   $mass, |float|, "element mass per unit length; a lumped mass matrix is formed (optional: default = 0.0)"
   $dampTag, |integer|, "tag of a previously defined damping object (optional)"

.. note::

   In Tcl, the older form of the command, without a :ref:`beamIntegration`, is still accepted, with the same section at all :math:`N` integration points, or with ``-sections $secTag1 ... $secTagN`` in place of ``$secTag``, and the integration type given with ``-integration`` (Lobatto, Legendre, Radau, NewtonCotes, Trapezoidal or CompositeSimpson; default = Lobatto):

   .. code-block:: tcl

      element forceBeamColumn $eleTag $iNode $jNode $numIntgrPts $secTag $transfTag <-integration $type> <-iter $maxIter $tol> <-mass $mass>

   New models should use the beamIntegration form, which is the only one available in Python.

.. note::

   The valid queries to a forceBeamColumn element when creating an ElementRecorder object are:
   
   #. force or globalForce
      
   #. localForce
      
   #. basicForce
      
   #. section $sectionNumber $arg1 $arg2 ... (note: $sectionNumer is integer 1 through $numIntegrPts)
      
   #. basicDeformation
      
   #. plasticDeformation
      
   #. inflectionPoint
      
   #. tangentDrift
      
   #. integrationPoints
      
   #. integrationWeights



References
----------

#. Neuenhofer, Ansgar, FC Filippou. Geometrically Nonlinear Flexibility-Based Frame Finite Element. ASCE Journal of Structural Engineering, Vol. 124, No. 6, June, 1998. ISSN 0733-9445/98/0006-0704-0711. Paper 16537. pp. 704-711.
       
#. Neuenhofer, Ansgar, FC Filippou. Evaluation of Nonlinear Frame Finite-Element Models. ASCE Journal of Structural Engineering, Vol. 123, No. 7, July, 1997. ISSN 0733-9445/97/0007-0958-0966. Paper No. 14157. pp. 958-966.
      
#. Neuenhofer, Ansgar, FC Filippou. ERRATA -- Geometrically Nonlinear Flexibility-Based Frame Finite Element. ASCE Journal of Structural Engineering, Vol. 124, No. 6, June, 1998. ISSN 0733-9445/98/0006-0704-0711. Paper 16537. pp. 704-711.

#. Taucer, Fabio F, E Spacone, FC Filippou. A Fiber Beam-Column Element for Seismic Response Analysis of Reinforced Concrete Structures. Report No. UCB/EERC-91/17. Earthquake Engineering Research Center, College of Engineering, University of California, Berkeley. December 1991.

#. Spacone, Enrico, V Ciampi, FC Filippou. A Beam Element for Seismic Damage Analysis. Report No. UCB/EERC-92/07. Earthquake Engineering Research Center, College of Engineering, University of California, Berkeley. August 1992.



      
