.. _J2Plasticity:

J2 Plasticity Material
^^^^^^^^^^^^^^^^^^^^^^

This command is used to construct an multi dimensional material object that has a von Mises (J2) yield criterion and isotropic hardening.

.. tabs::

   .. tab:: Tcl

      .. function:: nDMaterial J2Plasticity $matTag $K $G $sig0 $sigInf $delta $H <$eta>

   .. tab:: Python

      .. code-block:: python

         ops.nDMaterial('J2Plasticity', matTag, K, G, sig0, sigInf, delta, H, <eta>)


.. csv-table:: 
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $matTag, |integer|, unique tag identifying material
   $K, |float|,	   bulk modulus
   $G, |float|,	   shear modulus
   $sig0, |float|,	   initial yield stress
   $sigInf, |float|,	   final saturation yield stress
   $delta, |float|,	   exponential hardening parameter
   $H, |float|, linear hardening parameter
   $eta, |float|, "viscosity parameter; 0 for the rate-independent case (optional: default = 0.0)"

.. note::

   The material formulations for the J2 object are "ThreeDimensional," "PlaneStrain," "Plane Stress," "AxiSymmetric," and "PlateFiber."

THEORY:

The theory for the non hardening case can be found [[1]]

J2 isotropic hardening material class

Elastic Model

.. math::

   \sigma = K*trace(\epsilon_e) + (2*G)*dev(\epsilon_e)

Yield Function

.. math::

   \phi(\sigma, q) = \|\mathrm{dev}(\sigma)\| - \sqrt{\tfrac{2}{3}}\, q(\xi)

Saturation Isotropic Hardening with linear term

.. math::
   
   q(\xi) = \sigma_{\inf} + (\sigma_0 - \sigma_{\inf})\exp(-\delta\xi) + H\xi

At :math:`\xi = 0`, :math:`q = \sigma_0` (initial yield stress). As :math:`\xi \to \infty` with :math:`H = 0`, :math:`q \to \sigma_{\inf}` (saturation yield stress).

Flow Rules

.. math::

   \dot {\epsilon_p} = \gamma * \frac{\partial \phi}{\partial \sigma}

   \dot \xi = -\gamma * \frac{\partial \phi}{\partial q}

Linear Viscosity: :math:`\gamma = \frac{\phi}{\eta}` ( if :math:`\phi > 0` )

Backward Euler Integration Routine Yield condition enforced at time n+1

set :math:`\eta = 0` for rate independent case

Code Developed by: **Ed Love**
