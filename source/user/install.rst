.. _installation:

************
Installation
************

OpenSees can be used from two interpreters, **Tcl** and **Python**. The installation depends on which one you want to use. If you are not sure which to use, see :doc:`interpreters`.

.. tabs::

   .. tab:: Tcl

      The Tcl version of OpenSees is a single program, ``OpenSees``, that reads and runs Tcl scripts. It is distributed as a compressed folder containing two subfolders, which must be kept together:

      * ``bin`` - the ``OpenSees`` program
      * ``lib`` - the Tcl library files the program needs to start

      .. tabs::

         .. tab:: Windows

            **1. Download**

            Go to the `OpenSees download page <https://opensees.berkeley.edu/OpenSees/user/download.php>`_ and enter your email address (new users may be asked to register). Download the Windows version and extract it to ``C:\OpenSees``. You can use another folder, but then change ``C:\OpenSees`` in the steps below.

            **2. Add OpenSees to the PATH**

            OpenSees has no installer, so you must tell Windows where to find it by adding its ``bin`` folder to the **PATH** environment variable:

            #. In the Start menu search, type ``env`` and choose **Edit the system environment variables**.
            #. Click the **Environment Variables...** button at the bottom right of the window that appears.
            #. Under **User variables**, select the **Path** row and click **Edit**.
            #. Click **New** and enter:

               .. code-block:: none

                  C:\OpenSees\bin

            #. Click **OK** in each window to save the change.

            **3. Test the installation**

            #. Open a new Command Prompt (type ``cmd`` in the Start menu search). It must be a new window, opened after the PATH was changed.
            #. Type ``OpenSees`` and press Enter. The OpenSees banner and a prompt should appear.
            #. Type ``exit`` and press Enter to leave the program.

         .. tab:: macOS

            **1. Download**

            Go to the `OpenSees download page <https://opensees.berkeley.edu/OpenSees/user/download.php>`_ and enter your email address (new users may be asked to register). Download the macOS version for your computer: **ARM** for Apple silicon (M1, M2, ...) Macs, or **x86** for Intel Macs. To check which you have, choose **About This Mac** from the Apple menu.

            **2. Extract the download**

            Open a Terminal (in **Applications > Utilities**) and extract the file into a folder in your home directory, e.g. ``~/bin``. The file name depends on the version downloaded:

            .. code-block:: bash

               mkdir -p ~/bin
               tar -xzf ~/Downloads/OpenSeesMac3.8.0_ARM.tar.gz -C ~/bin

            This creates the folder ``~/bin/OpenSees3.8.0`` with ``bin`` and ``lib`` inside.

            **3. Add OpenSees to the PATH**

            Add the ``bin`` folder to the **PATH** by adding a line to the file ``~/.zshrc``, which the Terminal reads when it starts:

            .. code-block:: bash

               echo 'export PATH="$HOME/bin/OpenSees3.8.0/bin:$PATH"' >> ~/.zshrc

            **4. Test the installation**

            #. Open a new Terminal window, so that it reads the updated ``~/.zshrc``.
            #. Type ``OpenSees`` and press Return. The OpenSees banner and a prompt should appear.
            #. Type ``exit`` and press Return to leave the program.

            If macOS refuses to open OpenSees because it is from an unidentified developer, remove the quarantine flag that macOS put on the downloaded files, and try again:

            .. code-block:: bash

               xattr -dr com.apple.quarantine ~/bin/OpenSees3.8.0

         .. tab:: Linux

            Pre-built versions of the Tcl interpreter are not provided for Linux. Build OpenSees from the source code by following the instructions in :ref:`build`.

      .. note::

         Keep the ``bin`` and ``lib`` folders together. If the ``OpenSees`` program is copied somewhere on its own, it cannot find its Tcl library files and stops with an error such as::

            This probably means that Tcl wasn't installed properly.

         or ``invalid command name "model"``. Add the ``bin`` folder to the PATH instead of copying the program.

   .. tab:: Python

      There are two Python packages that provide OpenSees:

      * `OpenSeesPy <https://pypi.org/project/openseespy>`_, developed by Dr. Zhu and Prof. Scott at Oregon State University, provides Python bindings designed to feel like the Tcl commands.
      * `xara <https://xara.so>`__, developed by Claudio Perez and colleagues at UC Berkeley, exposes the new OpenSeesRT interpreter architecture and provides both a Tcl interpreter and a Python module.

      Both are developed utilizing the  `OpenSees GitHub repository <https://github.com/OpenSees/OpenSees>`_. They are installed with ``pip`` on Windows, macOS and Linux, once `Python <https://python.org>`_ itself is installed. Check each package's page for the Python versions it supports.

      .. tabs::

         .. tab:: OpenSeesPy

            **Install**

            .. code-block:: bash

               python -m pip install openseespy

            **Upgrade** to the latest version

            .. code-block:: bash

               python -m pip install --upgrade openseespy

            **Use** it in a script

            .. code-block:: python

               import openseespy.opensees as ops

            **Test the installation**

            .. code-block:: bash

               python -c "import openseespy.opensees as ops; ops.model('basic', '-ndm', 2); print('OpenSeesPy OK')"

         .. tab:: xara

            **Install**

            .. code-block:: bash

               python -m pip install xara

            **Upgrade** to the latest version

            .. code-block:: bash

               python -m pip install --upgrade xara

            **Use** it in a script

            .. code-block:: python

               import xara

            For details on how to run OpenSeesPy and OpenSees Tcl scripts with xara, see the package `documentation <https://xara.so>`__.

      .. note::

         #. On some systems the Python command is ``python3`` instead of ``python``.
         #. If you do not have permission to install packages for all users, add ``--user`` to the ``pip`` command, e.g. ``python -m pip install --user openseespy``. Installing into a `virtual environment <https://docs.python.org/3/library/venv.html>`_ avoids this, and keeps the packages for each project separate.
