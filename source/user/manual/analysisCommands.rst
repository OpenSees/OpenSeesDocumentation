.. _lblAnalysisCommands:

Analysis Commands
-----------------

.. toctree::
   :maxdepth: 1

   analysis/constraints
   analysis/numberer
   analysis/system
   analysis/test
   analysis/algorithm
   analysis/integrator
   analysis/analysis
   analysis/analyze
   analysis/eigen
   analysis/modalProperties
   analysis/responseSpectrumAnalysis
   analysis/modalResponse

.. rubric:: Background

As mentioned in the :doc:`Command Manual <../userManual>`, the **analysis** moves the model from one converged state to the next, through a number of trial steps. In OpenSees an analysis is not a single piece of code: it is assembled from several **component objects**, each responsible for one part of the solution procedure. Each component object is created with its own command:

#. **Constraint handler** (``constraints``) -- how the constraints of the model (supports, ``equalDOF``, ``rigidDiaphragm``, prescribed displacements, ...) are enforced when the equations are formed, e.g. by eliminating the constrained degrees of freedom (Plain, Transformation) or by adding them as penalty terms or Lagrange multipliers.
#. **DOF numberer** (``numberer``) -- the order in which the degrees of freedom of the nodes are numbered as equations. It affects the storage needed and the speed of the solution. 
#. **System of equations and solver** (``system``) -- how the system of linear equations :math:`K\,\Delta U = R` solved at every iteration is stored and solved: banded, profile or sparse storage, for a symmetric or a nonsymmetric stiffness matrix.
#. **Convergence test** (``test``) -- when the iterations of a step are accepted as converged, e.g. when the norm of the displacement increment or of the unbalanced force is below a tolerance.
#. **Solution algorithm** (``algorithm``) -- how equilibrium is found within a step: ``Linear`` solves once, ``Newton`` forms a new tangent stiffness at every iteration, ``ModifiedNewton`` keeps the tangent of the first iteration, and so on.
#. **Integrator** (``integrator``) -- how the analysis advances from one step to the next. For a static analysis it controls the load (``LoadControl``), a displacement (``DisplacementControl``) or the arc length (``ArcLength``); for a dynamic analysis it is the time integration scheme (``Newmark``, ``HHT``, ...). The integrator also forms the stiffness and unbalanced forces for the step, and updates the displacements (and, in a dynamic analysis, the velocities and accelerations) after each solution.

Because the components are independent objects, they can be combined freely: any solution algorithm can be used with any integrator, any system of equations, and so on. Changing one choice, such as the solver or the convergence test, does not require changing the others.

The components are defined first. The ``analysis`` command then assembles them into a static or a transient (dynamic) analysis, and the ``analyze`` command performs a number of steps. As can be seen in the code below, the user can **modify the analysis during the running of an analysis**, e.g. should one step fail the user can try a different set of options for that problem step to get the analysis through to completion.

.. tabs::

   .. tab:: Tcl

      .. code-block:: tcl

         constraints Plain
         numberer RCM
         system BandGeneral
         test NormDispIncr 1.0e-8 20
         algorithm Newton
         integrator LoadControl 0.1
         analysis Static
         set ok 0
         set step 0
         set numSteps 10
         while {$ok == 0 && $step < $numSteps} {
             set ok [analyze 1]
             if {$ok != 0} {
                 algorithm NewtonLineSearch 0.8
                 set ok [analyze 1]
                 algorithm Newton
             }
             incr step
         }

         if {$ok == 0} {
             puts "Analysis completed successfully."
         } else {
             puts "Analysis terminated early at step: $step."
         }

   .. tab:: Python

      .. code-block:: python

         constraints('Plain')
         numberer('RCM')
         system('BandGeneral')
         test('NormDispIncr', 1.0e-8, 20)
         algorithm('Newton')
         integrator('LoadControl', 0.1)
         analysis('Static')
         ok = 0
         step = 0
         numSteps = 10
         while ok == 0 and step < numSteps:
             ok = analyze(1)
             if ok != 0:
                 algorithm('NewtonLineSearch', 0.8)
                 ok = analyze(1)
                 algorithm('Newton')
             step += 1

         if ok == 0:
             print('Analysis completed successfully.')
         else:
             print(f'Analysis terminated early at step: {step}.')

The figure shows the components of an analysis as a class diagram (see the :doc:`Model Commands <modelCommands>` page for how to read it). Each component is a general category, and the commands above choose one of its types.

.. figure:: figures/OpenSeesAnalysis.svg
   :align: center
   :width: 100%
   :figclass: align-center

   Class diagram of an OpenSees analysis

The ``eigen``, ``modalProperties`` and ``responseSpectrumAnalysis`` commands perform other kinds of analysis on the same model: they compute the natural frequencies and mode shapes (``eigen``), modal properties such as participation factors and effective masses (``modalProperties``), and the response of each mode to a response spectrum (``responseSpectrumAnalysis``), which the user then combines, e.g. with the SRSS or CQC rule. The ``modalResponse`` command returns the response of an element to a mode shape alone, without changing the state of the model.
