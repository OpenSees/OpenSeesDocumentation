**************
Command Manual
**************

The commands, grouped by the task they perform:

.. _command-manual:

.. toctree::
   :maxdepth: 1

   manual/modelCommands
   manual/analysisCommands
   manual/outputCommands
   manual/miscCommands

.. rubric:: Background

OpenSees is an *object-oriented* framework. Each kind of thing in the program (a node, an element, a material, a solution algorithm, ...) is described by a **class**, which defines the data it holds and the operations it can perform. An **object** is one particular instance of a class: ``node 3 0.0 5.0`` creates one node object, and ``element elasticBeamColumn 1 1 2 ...`` creates one element object. Classes are organised in families. All elements, for example, provide the same basic operations: return the stiffness, return the resisting force, update the state for new nodal displacements. Each element type (``elasticBeamColumn``, ``forceBeamColumn``, ``quad``, ...) implements these operations in its own way. The rest of the program only uses the common operations, so the analysis does not need to know which element, material or transformation types a model contains.

OpenSees objects can be created and their operations accessed through a scripting language. In Tcl, OpenSees adds new commands to the Tcl interpreter; in Python, the ``openseespy`` module provides the same commands as functions (e.g. ``ops.node(...)``). Each command is bound to a C++ procedure in the OpenSees framework, which parses its arguments and creates or acts on the corresponding objects. This manual specifically documents these OpenSees commands. All the standard features of Tcl and Python (variables, loops, procedures, files, ...) remain available; see `tcl-lang.org <https://www.tcl-lang.org/>`_ and the `Python tutorial <https://docs.python.org/3/tutorial/>`_. Examples of commands that have been added to the interpreters for OpenSees are:

.. tabs::

   .. tab:: Tcl

      .. code-block:: tcl

         node 1 3.0 2.0    ;# create a node object with tag 1 at (3.0, 2.0) and add it to the domain
         analyze 2         ;# perform 2 analysis steps

   .. tab:: Python

      .. code-block:: python

         ops.node(1, 3.0, 2.0)    # create a node object with tag 1 at (3.0, 2.0) and add it to the domain
         ops.analyze(2)           # perform 2 analysis steps

To run a finite element simulation with OpenSees it helps to know the four main abstractions it is built on, which are also how the commands above are grouped:

.. figure:: manual/figures/OpenSeesMainAbstractions.svg
   :align: right
   :figwidth: 50%
   :width: 100%
   :figclass: align-right

   OpenSees Abstractions
   
1. The **Model Builder** creates the finite element model: nodes, elements, materials, constraints and loads (:doc:`model commands <manual/modelCommands>`). In an interpreter it is created by the ``model`` command (e.g. ``model basic -ndm 2 -ndf 3``), the first command of every script.

2. The **Domain** is the container for the model: it holds all the node, element, constraint and load objects created by the model builder. Each of these objects stores its own state, both the current (trial) state and the last committed (converged) state, so together they hold the state of the whole model.

3. The **Analysis** moves the model from one converged state to the next, through a number of trial steps. An analysis object is assembled from several objects: a constraint handler, a DOF numberer, a system of equations, a convergence test, a solution algorithm and an integrator (:doc:`analysis commands <manual/analysisCommands>`).

4. The **Recorders** are objects created to obtain output from the model, e.g. the history of a node displacement, and write the data to the screen, files or databases as the analysis proceeds. Results can also be queried directly from a script (:doc:`output commands <manual/outputCommands>`): an element force, a deformation or a nodal response quantity can be obtained from an object in the model at any point. The values can be printed or used in the script to decide what to do next.


