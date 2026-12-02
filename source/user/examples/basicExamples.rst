.. _lblBasicExamples:

Basic Examples
-----------------

The objective of the examples here is to provide new users of OpenSees (Open System for Earthquake Engineering Simulation) familiar structural engineering examples as a convenient method for learning how to use the software. The examples are very basic and just show the basic building blockes of an OpenSees script, namely:

#. Modeling:  The user first generates the model to be analyzed, which includes defining nodes, elements, constraints and loads
#. Output Specification: The user next specifies what ouput they would like to record while the analysis runs.
#. Analysis Options: The user specifies what type of analysis is to be performed, e.g. static or dynamix,  and what integration strategy, algorithm, how are constraints enforced and equilibrium defined, and how are the matrix equations stored and solved.
#. Running the Analysis: Finaly the user specifies the steps to run the analysis, which may be quite simple or in nonlinear problems more involved, e.g. steps to overcome non-convergence.

The examples are provided in increasing comp[lexity, starting with simple elastic frame problems and concluding with nonlinear soil-structure interaction problems.

.. note::

   These examples are only provided to build a new users knowledge on how nonlinear analysis can be performed in OpenSees. They are not provided to show **how best** to model such. 


.. toctree::
   :maxdepth: 1

   basicExamples/basicTruss
   basicExamples/elasticFrame
   basicExamples/elasticFrameDynamic
   basicExamples/momentCurvature




