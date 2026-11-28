SP_Constraint Commands
**********************

Commands to create single-point constraints, i.e. constraints on a single degree-of-freedom at a node.

.. toctree::
   :maxdepth: 1

   sp_constraint/fix
   sp_constraint/fixX
   sp_constraint/fixY
   sp_constraint/fixZ

.. rubric:: Background

Single point constraints (SP_Constraints) prescribe the response of a single degree-of-freedom at a node. They can be homogeneous (response **= 0.0**) or non-homogeneous.

Homogeneous constraints are added to a single node with the :ref:`fix` command. To aid model development, the :ref:`fixX`, :ref:`fixY`, and :ref:`fixZ` commands constrain, in one call, all nodes whose X, Y, or Z coordinate matches a specified value.

Non-homogeneous SP_Constraints prescribe a non-zero response, which can be constant or time varying. They are added with the :ref:`sp <Spload>` or :ref:`imposedMotion` commands inside the :ref:`plainPattern` or :ref:`multisupportExcitation` respective command.

The figure shows where these constraints are stored. Constraints created with **fix**, **fixX**, **fixY** and **fixZ** are added directly to the domain: they are always active and always hold the degree-of-freedom at zero. Constraints created with **sp** inside a Plain pattern are added to that load pattern, and their value is the specified value scaled by the pattern's time series. Constraints created with **imposedMotion** inside a MultipleSupport pattern are also added to that load pattern. They are of type ImposedMotionSP, a type of SP_Constraint, and take their value from a **groundMotion** defined in the same pattern. Constraints held in a load pattern are removed when the pattern is removed.

.. figure:: ../figures/OpenSeesSPConstraints.svg
   :align: center
   :width: 90%
   :figclass: align-center

   Where SP_Constraints are stored in the OpenSees domain
