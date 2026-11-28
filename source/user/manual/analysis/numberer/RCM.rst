.. _numbererRCM:

Reverse Cuthill-McKee Numberer
******************************

.. tabs::

   .. tab:: Tcl

      .. function:: numberer RCM

   .. tab:: Python

      .. code-block:: python

         ops.numberer('RCM')


.. rubric:: Discussion

This command is used to construct a Reverse Cuthill-McKee (RCM) degree-of-freedom numberer [1]_ [2]_. It reorders the nodes, using the graph of the nodes connected by elements, so as to reduce the bandwidth and profile of the matrix, and numbers the degrees-of-freedom of each node one after the other in that order.

.. note::

   #. RCM is the numberer to use with the banded and profile systems, e.g. **BandGeneral**, **BandSPD** and **ProfileSPD**, as their memory and time to solve depend on the bandwidth or profile.
   #. It is the default numberer if none has been created when the :ref:`analysis` command is given.
   #. For the sparse systems that reorder the equations themselves, e.g. **Umfpack**, **SuperLU** and **SparseSYM**, it makes little difference.

.. admonition:: Example:

   The following example creates a reverse Cuthill-McKee numberer.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            numberer RCM

      .. tab:: Python

         .. code-block:: python

            ops.numberer('RCM')

Code Developed by: |fmk|

.. [1] E. Cuthill and J. McKee, "Reducing the bandwidth of sparse symmetric matrices", Proceedings of the 24th National Conference of the ACM, 157-172, 1969.
.. [2] J. A. George and J. W-H. Liu, Computer Solution of Large Sparse Positive Definite Systems, Prentice-Hall, 1981.
