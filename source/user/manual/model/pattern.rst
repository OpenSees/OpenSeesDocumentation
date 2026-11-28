.. _pattern:

pattern Command
***************

The command has the following form:

.. tabs::

   .. tab:: Tcl

      .. function:: pattertn $type $tag $arg1 ...

   .. tab:: Python

      .. code-block:: python

         ops.pattern(type, tag, *args)

.. csv-table:: 
   :header: "Argument", "Type", "Description"
   :widths: 10, 10, 40

   $type, |string|, pattern type
   $tag,  |integer|,  unique epattern tag.
   $args, |list|,  a list of args

The following subsections contain information about **$type** and the specifics of the args required for each:

.. toctree::
   :maxdepth: 1

   pattern/plainPattern
   pattern/uniformExcitationPattern
   pattern/multiSupportPattern
   pattern/H5DRM

.. rubric:: Background   

The pattern command is used to construct a LoadPattern and add it to the Domain. Each LoadPattern in OpenSees has a TimeSeries associated with it. In addition it may contain ElementLoads, NodalLoads and SinglePointConstraints. Some of these SinglePoint constraints may be associated with GroundMotions.
	    
.. figure:: figures/OpenSeesLoads.png
	:align: center
	:width: 600px
	:figclass: align-center

	OpenSees Loads

