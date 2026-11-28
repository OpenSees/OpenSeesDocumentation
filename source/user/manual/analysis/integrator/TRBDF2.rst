.. _TRBDF2:

TRBDF2 Integrator
*****************

.. tabs::

   .. tab:: Tcl

      .. function:: integrator TRBDF2

   .. tab:: Python

      .. code-block:: python

         ops.integrator('TRBDF2')


.. rubric:: Discussion

This command is used to construct a TRBDF2 integrator, for a transient analysis. The TRBDF2 integrator is a composite scheme that alternates between the Trapezoidal scheme and a three point Backward Euler scheme. It does this in an attempt to conserve energy and momentum, something Newmark does not always do.

.. note::

   #. As opposed to dividing the time step in two, as outlined in the papers, the implementation alternates between the two integration strategies, i.e. the time step in the implementation is double that described in the papers.
   #. **Bathe** is another name for this integrator.

.. admonition:: Example:

   The following example creates a TRBDF2 integrator.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            integrator TRBDF2

      .. tab:: Python

         .. code-block:: python

            ops.integrator('TRBDF2')

Code Developed by: |fmk|
