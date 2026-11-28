.. _elementalDamping:

damping Command
***************

This command is used to construct a Damping object, a damping model that is assigned to elements. Unlike Rayleigh damping, a damping object can give, for example, a damping ratio that is nearly constant over a range of frequencies.

.. tabs::

   .. tab:: Tcl

      .. function:: damping $dampingType $dampingTag $arg1 $arg2 ...

   .. tab:: Python

      .. code-block:: python

         ops.damping(dampingType, dampingTag, *args)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $dampingType, |string|, type of damping
   $dampingTag, |integer|, unique tag among damping objects
   $arg1 $arg2 ..., |list|, arguments that depend on the type of damping

The following subsections contain information about **$dampingType** and the arguments required for each:

.. toctree::
   :maxdepth: 1

   elementalDamping/UniformDamping
   elementalDamping/URDDamping
   elementalDamping/SecStifDamping

.. rubric:: Assigning damping to elements

A damping object is assigned to an element with the ``-damp $dampingTag`` option at the end of the **element** command, e.g.:

.. code-block:: tcl

   element elasticBeamColumn $eleTag $iNode $jNode $A $E $G $J $Iy $Iz $transfTag <-mass $massDens> <-cMass> <-damp $dampingTag>

The elements that accept the ``-damp`` option include **elasticBeamColumn**, **dispBeamColumn**, **forceBeamColumn**, **zeroLength**, **quad**, **stdBrick**, **ShellMITC4**, **ShellDKGQ**, **ShellDKGT**, **ShellNLDKGQ**, **ShellNLDKGT** and **ASDShellQ4**.

A damping object can also be assigned to a group of elements with the ``-damp $dampingTag`` option of the :ref:`region` command:

.. code-block:: tcl

   region $regTag -ele $ele1 $ele2 ... -damp $dampingTag

.. note::

   #. The damping objects have common options ``-activateTime $Ta`` and ``-deactivateTime $Td``, the times at which the damping starts and stops acting, and an option to scale the damping by the value of a time series. This option is written ``-fact $tsTag`` or ``-factor $tsTag`` in Tcl, but only ``-factor $tsTag`` in Python.
   #. The damping is in addition to any Rayleigh or modal damping in the model.

.. admonition:: Example:

   The following example creates a uniform damping of **5%** between **1.0** and **100.0** Hz, and assigns it to elements **1** to **10**.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            damping Uniform 1 0.05 1.0 100.0
            region 1 -eleRange 1 10 -damp 1

      .. tab:: Python

         .. code-block:: python

            ops.damping('Uniform', 1, 0.05, 1.0, 100.0)
            ops.region(1, '-eleRange', 1, 10, '-damp', 1)
