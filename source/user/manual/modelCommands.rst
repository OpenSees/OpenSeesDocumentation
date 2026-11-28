Model Commands
--------------

The following are the commands added to the interpreter to define the **finite element model**:

.. toctree::
   :maxdepth: 1

   model/model
   model/node
   model/element
   model/spConstraints
   model/mpConstraints   
   model/timeSeries
   model/pattern
   material/uniaxialMaterial
   material/ndMaterial
   section
   model/geomTransf
   model/beamIntegration
   model/frictionModel
   model/damping
   model/mass
   model/region
   model/block

.. note::

   None of these commands are available **until** the model command has been called.

.. rubric:: Background

The model builder creates the objects that make up the **domain**. As mentioned in the :doc:`Command Manual <../userManual>`, the **Domain** is the container for the model: it holds all the **nodes**, **elements**, **constraints** and **loads**:

* Constraints are of two types. Single-point constraints (**SP_Constraints**) prescribe the value of one degree of freedom at a node, e.g. a support (``fix``). Multi-point constraints (**MP_Constraints**) relate the degrees of freedom at different nodes, e.g. a rigid floor diaphragm or a rigid link between two nodes (``equalDOF``, ``rigidDiaphragm``, ``rigidLink``).
* Loads are grouped in **load patterns**. A load pattern holds nodal loads (``load``), element loads (``eleLoad``) and single-point constraints for prescribed, possibly time-varying, displacements (``sp``). Each load pattern has a **time series**, which defines how the loads of the pattern vary with time (or with the load factor) during the analysis.

The figure shows these kind of objects (**classes**) and how they are related. Each box is a **class**. A line with a diamond means *contains*: the domain contains nodes, elements, constraints and load patterns, and a load pattern contains loads. A line with a triangle means *is a type of*: a ``Truss`` is a type of ``Element``, and a ``UniformExcitation`` is a type of ``LoadPattern``. Names in italics, like *Element*, are general categories: you never create "an element" as such, only a particular type of element, such as a truss or a beam.

.. figure:: figures/OpenSeesDomain.svg
   :align: center
   :width: 100%
   :figclass: align-center

   Class diagram of the OpenSees domain

Elements also need other objects that are not part of the domain: **materials**, **sections**, **geometric transformations**, and **integration** rules. These are created by the model builder, and an element refers to them by their tags. When an element is created it makes its own **copy** of each of them, because each element must keep its own state. For example, if all the columns of a frame use the same steel section and each section used the same steel material, each fiber of each section of each column still has its own stress-strain history, and each column's geometric transformation tracks that column's own deformed position. One definition can therefore be shared by any number of elements.
