.. _damping:

Damping Commands
****************

OpenSees provides several ways to add viscous damping to a model for a transient analysis:

* :ref:`rayleigh` damping, in which the damping matrix is a combination of the mass and stiffness matrices. It can be assigned to the whole model, or to parts of it with the :ref:`region` command.
* :ref:`modalDamping`, in which a damping ratio is given for each mode of vibration.
* :ref:`elementalDamping`, in which a damping object, e.g. one giving a uniform damping ratio over a range of frequencies [HuangEtAl2019]_ [TianEtAl2023]_, is assigned to elements.

.. toctree::
   :maxdepth: 1

   damping/rayleigh
   damping/modalDamping
   damping/elementalDamping

References
----------

.. [ChopraMcKenna2015] Chopra, A. K., & McKenna, F. (2016). Modeling viscous damping in nonlinear response history analysis of buildings for earthquake excitation. Earthquake Engineering & Structural Dynamics, 45(2), 193-211. https://onlinelibrary.wiley.com/doi/full/10.1002/eqe.2622
.. [MHScott2019] Scott, M. H. (2019, September 12). Be careful with modal damping. OpenSees Digital (formerly Portwood Digital). https://openseesdigital.com/2019/09/12/be-careful-with-modal-damping/
.. [HuangEtAl2019] Huang Y, Sturt R, Willford M. 2019. A damping model for nonlinear dynamic analysis providing uniform damping over a frequency range. Computers & Structures, 212, 101-109. https://doi.org/10.1016/j.compstruc.2018.10.016
.. [TianEtAl2023] Tian Y, Huang Y, Qu Z, Fei Y, Lu X. 2023. High-performance uniform damping model for response history analysis in OpenSees. Journal of Earthquake Engineering, https://dx.doi.org/10.1080/13632469.2022.2124557
