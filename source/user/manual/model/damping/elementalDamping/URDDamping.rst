
.. _URDDamping:

Universal Rate-Dependent (URD) Damping
**************************************

This command is used to construct a universal rate-dependent damping model, which can approximate an arbitrary relationship between damping and frequency [1]_.

Two ways to define URD damping are provided.

**Approach 1**  Only the target loss factor distribution is used. The command will calculate the best approximation using the least-squares approach. More details are provided in `reference [1] <http://dx.doi.org/10.1016/j.engstruct.2022.113894>`_.

.. tabs::

   .. tab:: Tcl

      .. function:: damping URD $dampingTag $n $freq1 $lossFactor1 ... $freqn $lossFactorn <-tol $tol> <-iter $maxIter> <-activateTime $Ta> <-deactivateTime $Td> <-fact $tsTag> <-print>

   .. tab:: Python

      .. code-block:: python

         ops.damping('URD', dampingTag, n, freq1, lossFactor1, ..., freqn, lossFactorn, '-tol', tol, '-iter', maxIter, '-activateTime', Ta, '-deactivateTime', Td, '-factor', tsTag, '-print')

.. csv-table:: 
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $dampingTag, |integer|, unique tag among damping objects
   $n, |integer|, number of frequency - loss factor pairs
   $freqj, |float|, "frequency of the **j** th pair, in cycles per unit time (e.g. Hz)"
   $lossFactorj, |float|, loss factor at the **j** th frequency
   $tol, |float|, "tolerance (relative error) used when calculating the best approximation (optional: default = 0.05)"
   $maxIter, |integer|, "maximum number of iterations used when calculating the best approximation (optional: default = 100)"
   $Ta, |float|, time at which the damping starts to act (optional: default = 0.0)
   $Td, |float|, time at which the damping stops acting (optional: default = no end)
   $tsTag, |integer|, "tag of a time series whose value scales the damping over time (optional). In Python the option is **-factor**; in Tcl **-fact** or **-factor**"
   -print, |string|, print the optimal parameters calculated for the URD damping (optional)
   

.. note::

   The loss factor can be set to twice the viscous damping ratio. For example, if a viscous damping ratio of 0.05 is to be used, then the loss factor would be 2 * 0.05 = 0.1.
   
   According to `reference [1] <http://dx.doi.org/10.1016/j.engstruct.2022.113894>`_ , the following commands are equivalent.
   
   .. code-block:: tcl

      damping Uniform 1 0.05 1.0 100.0 

      damping URD 1 2 1.0 0.10 100.0 0.10

	
**Approach 2**  Optimal parameters for URD damping are used. These parameters may be obtained using Matlab and other software to achieve the best approximation. More details are provided in `reference [1] <http://dx.doi.org/10.1016/j.engstruct.2022.113894>`_.

.. tabs::

   .. tab:: Tcl

      .. function:: damping URDbeta $dampingTag $nc $fc_1 $beta_1 ... $fc_nc $beta_nc <-activateTime $Ta> <-deactivateTime $Td> <-fact $tsTag>

   .. tab:: Python

      .. code-block:: python

         ops.damping('URDbeta', dampingTag, nc, fc_1, beta_1, ..., fc_nc, beta_nc, '-activateTime', Ta, '-deactivateTime', Td, '-factor', tsTag)

.. csv-table:: 
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $dampingTag, |integer|, unique tag among damping objects
   $nc, |integer|, number of terms of the vector **beta_opt**
   $fc_j, |float|, "the **j** th cutoff frequency, in cycles per unit time (e.g. Hz)"
   $beta_j, |float|, the **j** th term of the adjustment factor **beta_opt**
   $Ta, |float|, time at which the damping starts to act (optional: default = 0.0)
   $Td, |float|, time at which the damping stops acting (optional: default = no end)
   $tsTag, |integer|, "tag of a time series whose value scales the damping over time (optional). In Python the option is **-factor**; in Tcl **-fact** or **-factor**"
   
.. note::
    
	The loss factor at frequency `f` is:
	
	.. figure:: URDbetaDamping.png
		:align: center
		:width: 300px
		:figclass: align-center	
	


	
.. admonition:: Example:

   The following shows several examples to construct universal rate-dependent damping models with different target damping-frequency relation.

    .. code-block:: tcl

      damping URD 1 2 1.0 0.10 100.0 0.10 -tol 0.01
	  
      damping URDbeta 2 9 1.0 0.1101762430 1.7782794100 -0.0783418510 3.1622776602 0.0986952340 5.6234132519 -0.0505663180 10.0000000000 0.0834771114 17.7827941004 -0.0505663180 31.6227766017 0.0986952340 56.2341325190 -0.0783418510 100.0000000000 0.1101762430
	  
      damping URD 3 2 1.0 0.10 100.0 0.04
	  
      damping URD 4 2 1.0 0.04 100.0 0.10
	  
      damping URD 5 3 1.0 0.04  10.0 0.10 100.0 0.04
	  
      damping URD 6 5 1.0 0.04   5.0 0.10  10.0 0.06 50.0 0.10 100.0 0.04
	  
      damping URD 7 7 0.1 0.04   1.0 0.10   5.0 0.10 10.0 0.06  50.0 0.10 100 0.10 500.0 0.04
	  
      damping URD 8 6 0.1 0.02   1.0 0.04   5.0 0.04 10.0 0.10 100.0 0.10 500 0.02 -tol 0.1
	  	  
    .. figure:: URDdamping.jpg
		:align: center
		:width: 600px
		:figclass: align-center

		URD Damping

		
   The following is a complete Tcl example for an SDOF system.

   .. literalinclude:: URDDamping.tcl
      :language: tcl

**Code Developed by**: `Yuan Tian <https://ytian.pro>`_ (University of Science and Technology Beijing), Yuli Huang and `Xinzheng Lu <http://www.luxinzheng.net/english.htm>`_ (Tsinghua University).

**References**

.. [1] Tian Y, Fei Y, Huang Y, Lu X. 2022. `A universal rate-dependent damping model for arbitrary damping-frequency distribution <https://www.researchgate.net/publication/358212097_A_universal_rate-dependent_damping_model_for_arbitrary_damping-frequency_distribution>`_. `Engineering Structures`, 255: 113894. `http://dx.doi.org/10.1016/j.engstruct.2022.113894 <http://dx.doi.org/10.1016/j.engstruct.2022.113894>`_ (Available examples at: `http://pan.ustb.edu.cn/l/NHfFBB <http://pan.ustb.edu.cn/l/NHfFBB>`_ )

