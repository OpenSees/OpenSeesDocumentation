.. _eleResponse:

eleResponse Command
*******************

This command returns the current value of a response of an element. The responses that can be obtained are the same as those that can be recorded with the :ref:`elementRecorder`.

.. tabs::

   .. tab:: Tcl

      .. function:: eleResponse $eleTag $arg1 $arg2 ...

   .. tab:: Python

      .. code-block:: python

         values = ops.eleResponse(eleTag, *args)

.. csv-table:: 
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $eleTag, |integer|, tag of the element
   $arg1 $arg2 ..., |list|, "the response requested, passed to the element (the same arguments as for the :ref:`elementRecorder`)"

.. note::

   #. The values returned are for the current state of the element, as a list.
   #. The arguments depend on the type of element, and, for elements with sections or materials, on the section and material. See the page of the element for the responses it provides.

.. admonition:: Example:

   The following example obtains the forces in truss element **1**, and the stress in its material.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            set eleForces [eleResponse 1 forces]
            set eleMatStress [eleResponse 1 material stress]

      .. tab:: Python

         .. code-block:: python

            eleForces = ops.eleResponse(1, 'forces')
            eleMatStress = ops.eleResponse(1, 'material', 'stress')

Code Developed by: |fmk|
