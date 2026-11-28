
.. _SecStifDamping:

Secant Stiffness-Proportional Damping
*************************************

This command is used to construct a secant stiffness-proportional damping model [1]_.

.. tabs::

   .. tab:: Tcl

      .. function:: damping SecStiff $dampingTag $dampingFactor <-activateTime $Ta> <-deactivateTime $Td> <-fact $tsTag>

   .. tab:: Python

      .. code-block:: python

         ops.damping('SecStiff', dampingTag, dampingFactor, '-activateTime', Ta, '-deactivateTime', Td, '-factor', tsTag)

.. csv-table:: 
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $dampingTag, |integer|, unique tag among damping objects
   $dampingFactor, |float|, coefficient of the secant stiffness-proportional damping
   $Ta, |float|, time at which the damping starts to act (optional: default = 0.0)
   $Td, |float|, time at which the damping stops acting (optional: default = no end)
   $tsTag, |integer|, "tag of a time series whose value scales the damping over time (optional). In Python the option is **-factor**; in Tcl **-fact** or **-factor**"


.. figure:: SecStifDamping.png
	:align: center
	:width: 400px
	:figclass: align-center

	Secant Stiffness-Proportional Damping

.. admonition:: Example:

   The following example creates a secant stiffness-proportional damping with a damping factor of **0.05**.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            damping SecStiff 1 0.05

      .. tab:: Python

         .. code-block:: python

            ops.damping('SecStiff', 1, 0.05)


   The following is a complete Tcl example for an SDOF system.

   .. literalinclude:: SecStifDamping.tcl
      :language: tcl

**Code Developed by**: Yuli Huang and `Xinzheng Lu <http://www.luxinzheng.net/english.htm>`_ (Tsinghua University).

**References**

.. [1] Tian Y, Huang Y, Qu Z, Fei Y, Lu X. 2023. `High-performance uniform damping model for response history analysis in OpenSees <https://www.researchgate.net/publication/363845908_High-Performance_Uniform_Damping_Model_for_Response_History_Analysis_in_OpenSees>`_. `Journal of Earthquake Engineering`. `http://dx.doi.org/10.1080/13632469.2022.2124557 <http://dx.doi.org/10.1080/13632469.2022.2124557>`_

