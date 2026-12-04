.. _lblBasicExamples:

Basic Examples
-----------------

The objective of the examples here is to provide new users of OpenSees (Open System for Earthquake Engineering Simulation) familiar structural engineering examples as a convenient method for learning how to use the software. The examples are very basic and just show the basic building blockes of an OpenSees script, namely:

#. Modeling:  The user first generates the model to be analyzed, which includes defining nodes, elements, constraints and loads
#. Output Specification: The user next specifies what ouput they would like to record while the analysis runs.
#. Analysis Options: The user specifies what type of analysis is to be performed, e.g. static or dynamix,  and what integration strategy, algorithm, how are constraints enforced and equilibrium defined, and how are the matrix equations stored and solved.
#. Running the Analysis: Finaly the user specifies the steps to run the analysis, which may be quite simple or in nonlinear problems more involved, e.g. steps to overcome non-convergence.

The examples are provided in increasing complexity, starting with simple elastic frame problems and concluding with nonlinear soil-structure interaction problems.

.. note::

   These examples are only provided to build a new users knowledge on how nonlinear analysis can be performed in OpenSees. They are not provided to show **how best** to model such.

.. toctree::
   :maxdepth: 1

   basicExamples/basicTruss
   basicExamples/elasticFrame
   basicExamples/elasticFrameDynamic
   basicExamples/momentCurvature

   
Running the Examples
^^^^^^^^^^^^^^^^^^^^

Each example has a main script, provided in both Tcl and Python versions, that can be downloaded from the example's page. Save the script, along with any other files the example uses (e.g. ground motion records), to a folder, e.g. ``OpenSeesExamples`` in your home folder. The examples assume OpenSees has been installed following the :ref:`installation` instructions.

To run an example, open a terminal window, change to the folder containing the script, and start OpenSees (Tcl) or Python on the main script. The ``Truss`` example is used below; replace ``Truss`` with the name of the main script for the example you are running.

.. tabs::

   .. tab:: Windows

      **1. Open a terminal**

      Type ``cmd`` in the Start menu search and choose **Command Prompt**.

      **2. Change to the folder containing the script**

      .. code-block:: none

         cd %USERPROFILE%\OpenSeesExamples

      **3. Run the script**

      .. tabs::

         .. tab:: Tcl

            Either pass the script name to OpenSees when starting it:

            .. code-block:: none

               OpenSees Truss.tcl

            or start the OpenSees interpreter and then use the ``source`` command at the ``OpenSees >`` prompt:

            .. code-block:: none

               OpenSees
               OpenSees > source Truss.tcl

         .. tab:: Python

            .. code-block:: none

               python Truss.py

   .. tab:: macOS

      **1. Open a terminal**

      Open **Terminal**, found in **Applications > Utilities**, or press ``Cmd+Space`` and type ``Terminal``.

      **2. Change to the folder containing the script**

      .. code-block:: bash

         cd ~/OpenSeesExamples

      **3. Run the script**

      .. tabs::

         .. tab:: Tcl

            Either pass the script name to OpenSees when starting it:

            .. code-block:: bash

               OpenSees Truss.tcl

            or start the OpenSees interpreter and then use the ``source`` command at the ``OpenSees >`` prompt:

            .. code-block:: none

               OpenSees
               OpenSees > source Truss.tcl

         .. tab:: Python

            .. code-block:: bash

               python3 Truss.py

   .. tab:: Linux

      **1. Open a terminal**

      Press ``Ctrl+Alt+T`` on most distributions, or search for **Terminal** in the applications menu.

      **2. Change to the folder containing the script**

      .. code-block:: bash

         cd ~/OpenSeesExamples

      **3. Run the script**

      .. tabs::

         .. tab:: Tcl

            Either pass the script name to OpenSees when starting it:

            .. code-block:: bash

               OpenSees Truss.tcl

            or start the OpenSees interpreter and then use the ``source`` command at the ``OpenSees >`` prompt:

            .. code-block:: none

               OpenSees
               OpenSees > source Truss.tcl

         .. tab:: Python

            .. code-block:: bash

               python3 Truss.py

.. note::

   On some systems the Python command is ``python3`` instead of ``python`` (or vice versa). Use whichever starts the Python in which OpenSeesPy was installed.







