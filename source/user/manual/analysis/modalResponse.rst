.. _modalResponse:

modalResponse Command
*********************

This command returns the response of an element to a mode shape, e.g. the section forces, the nodal forces or the stresses that correspond to the mode.

.. tabs::

   .. tab:: Tcl

      .. function:: modalResponse $mode <-eps $eps> -ele $eleTag $arg1 $arg2 ...

   .. tab:: Python

      .. code-block:: python

         values = ops.modalResponse(mode, '-eps', eps, '-ele', eleTag, *args)

.. csv-table:: 
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $mode, |integer|, "The 1-based index of the mode."
   -eps, |string|, "Optional. Tells the command to linearize the response about the current state of the model. It must be given before -ele."
   $eps, |float|, "The factor applied to the mode shape, a small positive number such as 1.0e-6 (default: 1.0)."
   -ele, |string|, "Tells the command that the response is that of an element."
   $eleTag, |integer|, "The tag of the element."
   $arg1 $arg2 ..., |list|, "The response requested, passed to the element (the same arguments as for the :ref:`eleResponse`)."

.. rubric:: Discussion

The :ref:`responseSpectrumAnalysis` gives the response to a mode already multiplied by the participation factor and by the spectral ordinate, and replaces the state of the model with the modal displacements. This command returns the response to the mode shape alone and leaves the state of the model as it was, so that the response to the static loads is kept and the user can choose how to scale and combine the modes.

.. note::

   *  The command is available in versions after 3.8.0.
   *  This command can be used only if :ref:`eigen` and then :ref:`modalProperties` have been called. If :ref:`eigen` is called again, :ref:`modalProperties` must be called again too.
   *  The mode shape has the normalization of the last call to :ref:`modalProperties`: that of the eigenvectors computed by :ref:`eigen` or, with the **-unorm** option, the displacement normalization.
   *  The values are returned as a list. An error is given if the element does not provide the requested response.
   *  The state considered is the last committed one, i.e. the one at the end of the last analysis step. The command does not commit the model, does not change the time or the loads, and does not call the recorders.
   *  Loads already on the model, including element loads, do not contribute to the values returned.
   *  The command is not available, and gives an error, for the bearings whose state cannot be restored (elastomericBearingBoucWen, elastomericBearingUFRP, ElastomericX, LeadRubberX, HDR, TripleFrictionPendulum). An error is also given if the state of the element cannot be recomputed, e.g. for some viscous dampers when the nodes have a velocity.
   *  The command relies on the element and its materials going back to the last committed state. A few materials do not do it completely, e.g. HardeningMaterial after yielding and the TDConcrete family with creep: with these materials, use the command at the end of the analysis or in a separate model.
   *  Responses that a material gives only for the last committed state, as the stress of some soil materials (e.g. PressureDependMultiYield02), do not change with the mode and are returned as zero.
   *  Only element responses are available. Nodal values of the mode shape are given by the ``nodeEigenvector`` command, without the scaling of the **-unorm** option.

Theory
^^^^^^

Let :math:`u_0` be the committed displacements, :math:`\Phi_i` the eigenvector of mode :math:`i`, normalized as in :ref:`modalProperties`, and :math:`s(u)` the response requested, as a function of the displacements. The command returns

.. math::
   r_i = \frac{s\left(u_0 + \varepsilon\,\Phi_i\right) - s\left(u_0\right)}{\varepsilon}

where :math:`\varepsilon` is **$eps**. The response to mode :math:`i` for a response spectrum in direction :math:`j` is then

.. math::
   R_{ij} = \frac{MPF_{ij} \cdot RSf\left(T_i\right)}{\lambda_i}\,r_i

where :math:`MPF_{ij}` is the modal participation factor, :math:`RSf\left(T_i\right)` is the value of the response spectrum function at the period :math:`T_i` and :math:`\lambda_i` is the eigenvalue. This is the response given by the :ref:`responseSpectrumAnalysis` for a linear elastic model without loads. The product :math:`MPF_{ij}\,r_i` does not depend on the normalization of the eigenvectors, if :math:`MPF_{ij}` and :math:`r_i` come from the same call to :ref:`modalProperties`.

.. rubric:: Nonlinear models

The :ref:`eigen` uses the tangent stiffness of the current state, so it can also be called on a nonlinear model, e.g. after the vertical loads have been applied. Call :ref:`eigen` and :ref:`modalProperties` again if the state of a nonlinear model changes: the command does not detect it, and would apply the old mode shape to the new state.

*  **Linear elastic models**: the result is exact without the **-eps** option.
*  **Nonlinear elastic materials and geometric nonlinearity** (P-Delta or corotational transformations): use a small **$eps**. The result is the response linearized about the current state.
*  **Path-dependent materials** (plasticity, hysteresis, damage): use a small **$eps**. The result has a meaning only if the material follows, in the direction of the mode, the same tangent used by :ref:`eigen`. On a plastic branch, :math:`+\Phi_i` and :math:`-\Phi_i` can give loading and unloading, with different responses.

The command prints a warning if the response of the element is not linear in the mode shape or does not follow the tangent stiffness of the element. If the warning remains with a small **$eps**, the response to that mode is not unique.

.. warning::

   Quantities that are not linear in the displacements, such as the von Mises stress, cannot be combined over the modes. Obtain their components with this command, and compute them after the modal combination.

.. admonition:: Example

   The following example obtains the forces at the base of a cantilever with two masses for a response spectrum with constant acceleration in direction 1, using the SRSS combination, and adds them to the forces due to the vertical loads, that are still available after the modal responses have been computed. Units are **Newton**, **meters** and **seconds**.

   .. tabs::

      .. tab:: Tcl

         .. code-block:: tcl

            wipe
            model basic -ndm 2 -ndf 3
            node 1 0.0 0.0
            node 2 0.0 3.0 -mass 1000.0 1000.0 0.0
            node 3 0.0 6.0 -mass 1000.0 1000.0 0.0
            fix 1 1 1 1
            geomTransf Linear 1
            element elasticBeamColumn 1 1 2 0.09 3.0e10 6.75e-4 1
            element elasticBeamColumn 2 2 3 0.09 3.0e10 6.75e-4 1

            # static loads
            timeSeries Linear 1
            pattern Plain 1 1 {
                load 2 0.0 -9810.0 0.0
                load 3 500.0 -9810.0 0.0
            }
            constraints Transformation
            numberer RCM
            system BandGeneral
            test NormUnbalance 1.0e-6 10
            algorithm Linear
            integrator LoadControl 1.0
            analysis Static
            analyze 1
            loadConst -time 0.0

            # modes
            set numModes 2
            set lambdas [eigen $numModes]
            set props [modalProperties -return -unorm]
            set MPF [dict get $props partiFactorMX]

            # base shear and bending moment, SRSS combination
            set Sa 5.0
            set V2 0.0
            set M2 0.0
            for {set i 0} {$i < $numModes} {incr i} {
                set r [modalResponse [expr {$i+1}] -ele 1 force]
                set c [expr {[lindex $MPF $i]*$Sa/[lindex $lambdas $i]}]
                set V2 [expr {$V2 + ($c*[lindex $r 0])**2}]
                set M2 [expr {$M2 + ($c*[lindex $r 2])**2}]
            }

            # the response to the static loads has not changed
            set static [eleResponse 1 force]
            puts "V = [lindex $static 0] +/- [expr {sqrt($V2)}]"
            puts "M = [lindex $static 2] +/- [expr {sqrt($M2)}]"

      .. tab:: Python

         .. code-block:: python

            from math import sqrt
            import opensees as ops

            ops.wipe()
            ops.model('basic', '-ndm', 2, '-ndf', 3)
            ops.node(1, 0.0, 0.0)
            ops.node(2, 0.0, 3.0, '-mass', 1000.0, 1000.0, 0.0)
            ops.node(3, 0.0, 6.0, '-mass', 1000.0, 1000.0, 0.0)
            ops.fix(1, 1, 1, 1)
            ops.geomTransf('Linear', 1)
            ops.element('elasticBeamColumn', 1, 1, 2, 0.09, 3.0e10, 6.75e-4, 1)
            ops.element('elasticBeamColumn', 2, 2, 3, 0.09, 3.0e10, 6.75e-4, 1)

            # static loads
            ops.timeSeries('Linear', 1)
            ops.pattern('Plain', 1, 1)
            ops.load(2, 0.0, -9810.0, 0.0)
            ops.load(3, 500.0, -9810.0, 0.0)
            ops.constraints('Transformation')
            ops.numberer('RCM')
            ops.system('BandGeneral')
            ops.test('NormUnbalance', 1.0e-6, 10)
            ops.algorithm('Linear')
            ops.integrator('LoadControl', 1.0)
            ops.analysis('Static')
            ops.analyze(1)
            ops.loadConst('-time', 0.0)

            # modes
            numModes = 2
            lambdas = ops.eigen(numModes)
            props = ops.modalProperties('-return', '-unorm')
            MPF = props['partiFactorMX']

            # base shear and bending moment, SRSS combination
            Sa = 5.0
            V2 = M2 = 0.0
            for i in range(numModes):
                r = ops.modalResponse(i + 1, '-ele', 1, 'force')
                c = MPF[i]*Sa/lambdas[i]
                V2 += (c*r[0])**2
                M2 += (c*r[2])**2

            # the response to the static loads has not changed
            static = ops.eleResponse(1, 'force')
            print('V =', static[0], '+/-', sqrt(V2))
            print('M =', static[2], '+/-', sqrt(M2))

.. seealso::

   :ref:`eigen`, :ref:`modalProperties`, :ref:`responseSpectrumAnalysis`, :ref:`eleResponse`

Code Developed by: **Salvatore Sessa**, University of Naples Federico II
