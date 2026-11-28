.. _contribute:

*********************************
Contributing Code & Documentation
*********************************

Code Contribution
=================

To contribute code (e.g. a material model or an element), submit a pull request to the `OpenSees GitHub page <https://github.com/OpenSees/OpenSees>`_. Make sure the pull request has no merge conflicts with the OpenSees repository, and please include documentation for the new command, as described below.

Documentation
=============

To contribute documentation, submit a pull request to the `OpenSeesDocumentation GitHub page <https://github.com/OpenSees/OpenSeesDocumentation>`_. The documentation is written in `reStructuredText <https://www.sphinx-doc.org/en/master/usage/restructuredtext/basics.html>`_ and built with `Sphinx <https://www.sphinx-doc.org>`_.

Building the documentation
--------------------------

Before submitting a pull request, build the documentation on your own computer and check that your pages have no errors or warnings:

.. code-block:: bash

   python -m pip install -r requirements.txt
   make html

The pages are written to ``build/html``; open ``build/html/index.html`` in a browser. Sphinx lists errors and warnings as it builds. Fix any that refer to your files, e.g. an undefined label, a malformed table, or a page that "isn't included in any toctree".

Layout of a command page
------------------------

Each command has its own page, laid out in the same order:

#. **Label and title.** A label, so that other pages can link to it, followed by the title. The title is underlined with ``*`` characters, at least as long as the title.
#. **Description.** One or two sentences saying what the command constructs and what it is used for, starting "This command is used to construct ...". Add an equation if it makes the behavior clear.
#. **Syntax**, in a **Tcl** and a **Python** tab (see below).
#. **Argument table**, listing every argument with its type and description. For an optional argument give its default value, e.g. "(optional: default = 1.0)".
#. **Notes** (optional), a numbered list of things the user needs to know: restrictions, how the command interacts with other commands, and behavior that may be unexpected.
#. **Warnings** (optional), for mistakes that OpenSees does not check for.
#. **Example**, in a **Tcl** and a **Python** tab.
#. **Figures** (optional), e.g. a diagram of the model or a class diagram.
#. **References** (optional).
#. **Code Developed by**, naming the developer.

Tcl and Python
--------------

OpenSees can be used from both a Tcl and a Python interpreter, so the syntax and the examples are given for both, in tabs:

* In the **Tcl** tab, the syntax is given with a ``.. function::`` directive. Arguments are written as ``$name``, optional arguments in ``<...>``, and a list of **n** values as ``(n $values)``.
* For a command with **no arguments**, e.g. ``wipe``, use ``.. describe::`` instead of ``.. function::``, which would display it as ``wipe()``.
* In the **Python** tab, the syntax is given as a ``python`` code block calling ``ops.commandName(...)``, as it would be written after ``import openseespy.opensees as ops``. String arguments, including flags such as ``'-factor'``, are quoted, and lists of values are written as ``*values``.
* If the command is not available in Python, the Python tab says **Not available in the Python interpreter.** and a note says so. The same applies to a command that is only available if OpenSees is built with an optional library.
* For commands where Tcl and Python are written differently, e.g. load patterns, whose loads are given inside curly brackets ``{...}`` in Tcl but as separate commands in Python, the example may instead show the Tcl code followed by the Python code, so that the difference can be seen without switching tabs.

Check the syntax, argument names and default values against the source code of both interpreters, and run the Tcl and Python examples, before submitting.

Formatting
----------

* **Argument tables** use ``csv-table`` with the three columns *Argument*, *Type* and *Description*. The types are written with the substitutions ``|integer|``, ``|float|``, ``|string|``, ``|listInt|`` and ``|listFloat|``. A description that contains a comma must be put in double quotes, otherwise the comma starts a new column and the table is not displayed.
* **Notes** use a ``.. note::`` block containing a numbered list (``#.``).
* **Equations** use a ``.. math::`` block, or ``:math:`...``` in a sentence.
* **Links** to other pages use ``:ref:`label``` with the label of the page, e.g. ``:ref:`fix```.
* **Figures** are placed in a ``figures`` folder next to the page. SVG is preferred to PNG or GIF, as it stays sharp at any size and can be edited. Diagrams should use the same style as the existing ones, e.g. ``user/manual/figures/OpenSeesDomain.svg``.
* **Units:** state the units used in an example, e.g. with a comment ``# units: kip, inch, second`` at the start of the code.
* **New pages** must be added to the ``toctree`` of the page that lists them, e.g. ``timeSeries.rst`` for a new time series. Index pages use ``:maxdepth: 1``.
* **Developer names** are given with a substitution defined in ``conf.py``, e.g. ``|fmk|``. Add one for yourself if it does not exist.

Template
--------

The following is a template for a new command page, for a made-up material **MyMaterial**. Copy it, replace the text, and delete the parts that are not needed.

.. code-block:: rst

   .. _MyMaterial:

   MyMaterial Material
   *******************

   This command is used to construct a MyMaterial uniaxial material, which ... It is
   used, for example, to model ...

   .. tabs::

      .. tab:: Tcl

         .. function:: uniaxialMaterial MyMaterial $matTag $E $Fy <-b $b>

      .. tab:: Python

         .. code-block:: python

            ops.uniaxialMaterial('MyMaterial', matTag, E, Fy, '-b', b)

   .. csv-table::
      :header: "Argument", "Type", "Description"
      :widths: 10, 10, 40

      $matTag, |integer|, unique tag among uniaxial materials
      $E, |float|, initial elastic modulus
      $Fy, |float|, yield stress
      $b, |float|, "strain-hardening ratio, i.e. the ratio of the post-yield to the initial modulus (optional: default = 0.0)"

   The stress is given by:

   .. math::

      \sigma = E \, \varepsilon \quad \text{for} \quad |\sigma| < F_y

   .. note::

      #. A restriction, or how the command interacts with other commands.
      #. Behavior the user might not expect.

   .. warning::

      A mistake that OpenSees does not check for.

   .. admonition:: Example:

      The following example creates a MyMaterial material with tag **1**, an elastic
      modulus of **29000.0**, a yield stress of **60.0** and a strain-hardening ratio
      of **0.01**.

      .. tabs::

         .. tab:: Tcl

            .. code-block:: tcl

               # units: kip, inch
               uniaxialMaterial MyMaterial 1 29000.0 60.0 -b 0.01

         .. tab:: Python

            .. code-block:: python

               # units: kip, inch
               ops.uniaxialMaterial('MyMaterial', 1, 29000.0, 60.0, '-b', 0.01)

   .. admonition:: Reference:

      Author, A., "Title of the paper," Journal, volume, pages, year.

   Code Developed by: |fmk|
