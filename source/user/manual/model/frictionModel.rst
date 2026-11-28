.. _frictionModel:

frictionModel Command
*********************

This command is used to construct a friction model object, which specifies the behavior of the coefficient of friction in terms of the absolute sliding velocity and the normal force (or pressure) on the contact area. Friction models are used by the sliding bearing elements: :ref:`FlatSliderBearingElement`, :ref:`SingleFrictionPendulumBearing`, :ref:`RJWatsonEQSBearing` and :ref:`TripleFrictionPendulum`.

.. tabs::

   .. tab:: Tcl

      .. function:: frictionModel $frnType $frnTag $frnArgs

   .. tab:: Python

      .. code-block:: python

         ops.frictionModel(frnType, frnTag, *frnArgs)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $frnType, |string|, the friction model type
   $frnTag, |integer|, unique tag identifying the friction model
   $frnArgs, |list|, a list of arguments; the number and type depend on the friction model type

The following friction models are available:

.. toctree::
   :maxdepth: 1

   frictionModel/Coulomb
   frictionModel/VelDependent
   frictionModel/VelNormalFrcDep
   frictionModel/VelPressureDep
   frictionModel/VelDepMultiLinear

.. note::

   The response of the friction model of a bearing element can be recorded with an :ref:`elementRecorder` using the element query ``frictionModel`` followed by one of ``normalForce``, ``velocity``, ``frictionForce``, or ``frictionCoeff``, e.g.

   .. code-block:: tcl

      recorder Element -file mu.out -time -ele 1 frictionModel frictionCoeff

Code Developed by: |andreas| at University of California, Berkeley.
