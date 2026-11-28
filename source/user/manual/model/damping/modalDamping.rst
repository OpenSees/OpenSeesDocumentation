.. _modalDamping:

modalDamping Command
********************

This command is used to assign a viscous damping ratio to each mode of vibration of the model. The modes must first be computed with the **eigen** command.

There are two forms of the command, which differ in how the damping is included in the analysis (see note 3):

.. tabs::

   .. tab:: Tcl

      .. function:: modalDamping $factor1 <$factor2 ...>

      .. function:: modalDampingQ $factor1 <$factor2 ...>

   .. tab:: Python

      .. code-block:: python

         ops.modalDamping(*factors)

         ops.modalDampingQ(*factors)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $factor1 $factor2 ..., |listFloat|, "damping ratio of each mode, e.g. 0.05 for 5%. If only one value is given, it is used for all the modes"

.. note::

   #. The **eigen** command must be called first. The damping is applied to the modes it computed.
   #. If fewer ratios than modes are given (other than a single value), the remaining modes have no damping. Extra ratios are ignored.
   #. **modalDamping** adds the modal damping matrix to the tangent (system) matrix, as well as the damping forces to the right-hand side. The modal damping matrix is full, but only the terms that the system of equations stores are added, e.g. with a banded system only the terms within the band; the others are ignored. Unless a full system (e.g. **FullGeneral**) is used, the tangent is therefore approximate and iteration is needed for a converged solution, so the **Linear** algorithm should not be used [MHScott2019]_.
   #. **modalDampingQ** only adds the damping forces to the right-hand side, as in Perform3D, and leaves the tangent unchanged. With **modalDampingQ** iteration is always required at every step, so a linear solution algorithm or an explicit integrator will not give the correct result.
   #. Modes higher than those computed by **eigen** are not damped, which can lead to spurious high-frequency response [ChopraMcKenna2015]_.

.. admonition:: Example:

   The following example computes the first **2** modes of the model, and assigns a damping ratio of **5%** to the first mode and **2%** to the second.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            set numModes 2
            eigen $numModes
            modalDamping 0.05 0.02

      .. tab:: Python

         .. code-block:: python

            numModes = 2
            ops.eigen(numModes)
            ops.modalDamping(0.05, 0.02)

Code Developed by: |fmk|
