.. _numbererAMD:

Approximate Minimum Degree Numberer
***********************************

.. tabs::

   .. tab:: Tcl

      .. function:: numberer AMD

   .. tab:: Python

      .. code-block:: python

         ops.numberer('AMD')


.. rubric:: Discussion

This command is used to construct an Approximate Minimum Degree (AMD) degree-of-freedom numberer [1]_ [2]_ [3]_. It reorders the nodes, using the graph of the nodes connected by elements, with the approximate minimum degree algorithm, which aims to reduce the fill-in when the matrix is factored, and numbers the degrees-of-freedom of each node one after the other in that order.

.. note::

   #. Minimum degree orderings reduce fill-in rather than bandwidth, so for the banded and profile systems, e.g. **BandGeneral** and **ProfileSPD**, :ref:`numbererRCM` is usually the better choice.

.. admonition:: Example:

   The following example creates an approximate minimum degree numberer.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            numberer AMD

      .. tab:: Python

         .. code-block:: python

            ops.numberer('AMD')

Code Developed by: |fmk|

.. [1] P. Amestoy, T. A. Davis and I. S. Duff, "Algorithm 837: AMD, an approximate minimum degree ordering algorithm", ACM Transactions on Mathematical Software, 30(3), 381-388, 2004.
.. [2] P. Amestoy, T. A. Davis and I. S. Duff, "An approximate minimum degree ordering algorithm", SIAM Journal on Matrix Analysis and Applications, 17(4), 886-905, 1996.
.. [3] T. A. Davis, Direct Methods for Sparse Linear Systems, SIAM, Philadelphia, 2006.
