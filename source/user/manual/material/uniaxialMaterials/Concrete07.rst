.. _Concrete07:

Concrete07 Material
*******************

.. tabs::

   .. tab:: Tcl

      .. function:: uniaxialMaterial Concrete07 $matTag $fc $ec $Ec $ft $et $xp $xn $r

   .. tab:: Python

      .. code-block:: python

         ops.uniaxialMaterial('Concrete07', matTag, fc, ec, Ec, ft, et, xp, xn, r)

.. csv-table::
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $matTag, |integer|, unique uniaxial material tag
   $fc, |float|, "concrete compressive strength (negative)"
   $ec, |float|, "strain at the compressive strength (negative)"
   $Ec, |float|, initial elastic modulus
   $ft, |float|, "tensile strength (positive)"
   $et, |float|, tensile strain at the tensile strength
   $xp, |float|, "non-dimensional strain, relative to $et, at which the straight-line descent of the tension envelope begins"
   $xn, |float|, "non-dimensional strain, relative to $ec, at which the straight-line descent of the compression envelope begins"
   $r, |float|, parameter controlling the nonlinear descending branch


.. rubric:: Discussion

This command is used to construct a Concrete07 material, an implementation of the concrete model of Chang and Mander [1]_, described by Waugh [2]_. The envelopes in compression and tension are defined by the Tsai equation, and the cyclic rules of Chang and Mander are built in, with three simplifications:

* the unloading and reloading curves are tri-linear, rather than power functions, for efficiency and numerical stability;
* the shift of the tension envelope after a compressive reversal is not included;
* the curve rejoins the monotonic envelope at the strain at which it unloaded, rather than requiring additional strain.

For confined concrete, the confined strength and strain, :math:`f'_{cc}` and :math:`\varepsilon'_{cc}`, are used for **$fc** and **$ec**, and :math:`r` is reduced; the tension envelope is that of unconfined concrete.

Compared with Concrete03, the model gives larger residual displacements, a higher initial stiffness and a much slower softening in tension.

.. note::

   #. The compressive parameters, **$fc** and **$ec**, are negative.
   #. For unconfined concrete, Chang and Mander give, with :math:`f'_c` in MPa: :math:`E_c = 8200 \, (f'_c)^{3/8}`, :math:`\varepsilon'_c = (f'_c)^{1/4}/1153`, and :math:`r = f'_c/5.2 - 1.9`. Typical values of :math:`x_n` and :math:`x_p` are 2.3 and 2.0.
   #. With no axial load, a section in cyclic loading tends to a strain of about -0.00002 if uncracked, or 5% of the peak strain once cracked. Applying the self-weight axial load is recommended; a load of less than 0.05% of :math:`f'_c A_g` is enough.

.. admonition:: Example:

   The following example defines a Concrete07 material for a 41.4 MPa (6.0 ksi) unconfined concrete, in ksi units, with the parameters from the expressions in note 2.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            uniaxialMaterial Concrete07 1 -6.0 -0.0022 4830.0 0.58 0.00024 2.0 2.3 6.06

      .. tab:: Python

         .. code-block:: python

            ops.uniaxialMaterial('Concrete07', 1, -6.0, -0.0022, 4830.0, 0.58, 0.00024, 2.0, 2.3, 6.06)

.. [1] Chang, G.A. and Mander, J.B. "Seismic Energy Based Fatigue Damage Analysis of Bridge Columns: Part 1 - Evaluation of Seismic Capacity", NCEER Technical Report NCEER-94-0006, State University of New York, Buffalo, 1994.
.. [2] Waugh, J. "Nonlinear Analysis of T-Shaped Concrete Walls Subjected to Multi-Directional Displacements", PhD Thesis, Iowa State University, 2009.

Code Developed by: Jonathan Waugh and Sri Sritharan, Iowa State University
