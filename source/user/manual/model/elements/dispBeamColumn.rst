.. _dispBeamColumn:


Displacement-Based Beam Column Element
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

This command is used to construct a displacementBeamColumn element object. A variety of numerical integration options are available for the element state determination and encompass both distributed plasticity and pla\
stic hinge integration, see :ref:`beamIntegration` options. The element if formulated in a basic system, given by its end rotations and axial deformation. The geometric transformation between this basic system and the 2d or 3d system comprisomg nodal displacements and rotations, is provided by the geometric transformation, see :ref:`geomTransf` options.  

.. note::

   The displacement based beam column element uses shape functions to determine the displacement field along the element length. This is typical formulation used for elements in the finite element method. As a consequence, section forces satisfy weak-equilibrium with element end forces. For a discussion on the consequences of weak equilibrium and of the differences between this **displacement** based beam column element and the **force** based element see `this post on portwooddigital <https://portwooddigital.com/2020/02/23/a-tale-of-two-element-formulations/>`__

.. tabs::

   .. tab:: Tcl

      .. function:: element dispBeamColumn $eleTag $iNode $jNode $transfTag $integrationTag <-mass $mass> <-cMass> <-damp $dampTag>

   .. tab:: Python

      .. code-block:: python

         ops.element('dispBeamColumn', eleTag, iNode, jNode, transfTag, integrationTag, <'-mass', mass>, <'-cMass'>, <'-damp', dampTag>)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $eleTag, |integer|, unique element object tag
   $iNode $jNode, |integer|, end nodes
   $transfTag, |integer|, tag of a previously defined :ref:`geomTransf`
   $integrationTag, |integer|, "tag of a previously defined :ref:`beamIntegration`, which gives the integration points and their sections"
   $mass, |float|, "element mass per unit length (optional: default = 0.0)"
   -cMass, |string|, "form a consistent mass matrix (optional: default = lumped mass matrix)"
   $dampTag, |integer|, "tag of a previously defined damping object (optional)"

.. note::

   In Tcl, the older form of the command, without a :ref:`beamIntegration`, is still accepted, with the same section at all :math:`N` integration points, or with ``-sections $secTag1 ... $secTagN`` in place of ``$secTag``, and the integration type given with ``-integration`` (Lobatto, Legendre, Radau, NewtonCotes, Trapezoidal or CompositeSimpson; default = Lobatto):

   .. code-block:: tcl

      element dispBeamColumn $eleTag $iNode $jNode $numIntgrPts $secTag $transfTag <-integration $type> <-mass $mass> <-cMass>

   New models should use the beamIntegration form, which is the only one available in Python.

.. note::

   The valid queries to a dispBeamColumn element when creating an ElementRecorder object are:
   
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



      
