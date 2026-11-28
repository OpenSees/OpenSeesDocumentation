.. _getCrdTransfTags:

getCrdTransfTags Command
************************

This command returns a list of the tags of all the coordinate transformations (created with the :ref:`geomTransf` command) in the model.

.. tabs::

   .. tab:: Tcl

      .. describe:: getCrdTransfTags

   .. tab:: Python

      .. code-block:: python

         tags = ops.getCrdTransfTags()

.. admonition:: Example:

   The following example creates three coordinate transformations, then sets the variable **allTags** to the list of their tags and prints it.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            model BasicBuilder -ndm 3 -ndf 6
            geomTransf Linear 1 0 -1 0
            geomTransf Linear 2 0 -1 0
            geomTransf PDelta 3 1 0 0
            set allTags [getCrdTransfTags]
            puts $allTags

      .. tab:: Python

         .. code-block:: python

            ops.model('basic', '-ndm', 3, '-ndf', 6)
            ops.geomTransf('Linear', 1, 0, -1, 0)
            ops.geomTransf('Linear', 2, 0, -1, 0)
            ops.geomTransf('PDelta', 3, 1, 0, 0)
            allTags = ops.getCrdTransfTags()
            print(allTags)

Code Developed by: |fmk|
