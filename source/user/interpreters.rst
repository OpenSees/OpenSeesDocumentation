
*********************
OpenSees Interpreters
*********************

In computer science, an interpreter is a computer program that directly executes instructions written in a programming or scripting language, without requiring them previously to have been compiled into a machine language program. Matlab is a great example of an interpreter. The scripts that the user provides, e.g. a .m file if the user is using Matlab, contains a sequence of instructions written in some high level scripting language. For performing finite element analysis using OpenSees two popular scripting languages, **Tcl** and **Python** have been extended, by extended we mean additional commands have been added to the languages.

The extensions add **IDENTICAL** commands, with the same arguments, to both languages; only the way a command is written differs. For example, to add node 3 at location (168.0, 0.0):

.. tabs::

   .. tab:: Tcl

      .. code-block:: tcl

         node 3 168.0 0.0

   .. tab:: Python

      .. code-block:: python

         import openseespy.opensees as ops

         ops.node(3, 168.0, 0.0)

In order to perform finite element analysis using either **Tcl** or **Python**, the user must understand the existing commands available in the scripting languages (and here the **Tcl** and **Python** languages will differ) and the new commands. 

.. warning::

   To **know and use** the commands in a programming language in order to develop an application (**coding**) is one thing. To **program** in a language is something different. **Programming** involves creativity and thinking at a higher level, thinking in terms of problem solving, what are the abstractions and algorithms that can be employed to solve the problem. Programmers finally use code to express their thoughts of how to solve the problem. All programmers are coders. Most coders are **NOT** programmers. To utilize the OpenSees interpreters effectively **YOU WANT TO BECOME A PROGRAMMER**.

How the Interpreters are Built
==============================

OpenSees itself is a library of C++ classes: the domain, nodes, elements, materials, solvers, analysis algorithms and recorders that do the finite element work. The interpreters are not separate implementations of OpenSees. Each consists of a small amount of interpreter-specific code, which reads the commands in a script and passes their arguments on to the C++ classes, compiled and linked with the same OpenSees C++ library (:numref:`fig-OpenSeesInterpreters`):

* **OpenSees** is an executable program containing the Tcl interpreter. A Tcl script is run with ``OpenSees model.tcl``.
* **OpenSeesPy** is a module loaded into the Python interpreter. A Python script uses it after ``import openseespy.opensees as ops``.

.. _fig-OpenSeesInterpreters:

.. figure:: figures/OpenSeesInterpreters.svg
   :align: center
   :width: 70%

   The Tcl and Python interpreters are linked with the same OpenSees C++ library.

Because both interpreters run the same compiled C++ code, the same model gives the same results, to within machine precision and round-off, whether it is written in Tcl or Python. The parallel interpreters, OpenSeesSP and OpenSeesMP, are built the same way, with the Tcl interpreter.
