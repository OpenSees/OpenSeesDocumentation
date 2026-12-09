.. OpenSees documentation master file, created by
   sphinx-quickstart on Mon Jan 13 09:11:34 2020.
   You can adapt this file completely to your liking, but it should at least
   contain the root `toctree` directive.

======================
OpenSees Documentation
======================

The `Open System for Earthquake Engineering Simulation (OpenSees) <https://github.com/OpenSees/OpenSees>`_ is a software framework for simulating the dynamic response of structural and geotechnical systems. OpenSees was originally developed as the computational platform for research in performance-based earthquake engineering at the Pacific Earthquake Engineering Research Center. It is now widely used as a finite element application to study response of structures across all natural hazards including Fire, Wind, Earthquake, and Wave action due to Tsunami or Storm Surge.

As part of the code development efforts, a number of applications built using the framework are made available. The usage of some of these applications, most notably the **Python** and **Tcl** OpenSees interpreters, is presented in the following chapters.

.. _user-manual:

.. toctree::
   :caption: Applications for Users
   :maxdepth: 1
   :numbered: 5

   user/interpreters
   user/install
   user/userManual
   user/userExamples
   user/messageBoard
   developer/license


The OpenSees framework is presented in the following chapters for developers wishing to create their own applications or extend the existing applications.

.. _developer-manual:

.. toctree::
   :caption: Framework for Developer
   :maxdepth: 2
   :numbered: 3

   developer/sourceCode
   developer/build
   developer/references
   developer/extend
   developer/contribute
   developer/issues
