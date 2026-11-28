.. _build:

*****************
Building OpenSees
*****************

This chapter explains how to build the OpenSees applications and the OpenSeesPy Python module from source. The build uses `CMake <https://cmake.org/>`_ to configure and compile the code, and `Conan <https://conan.io/>`_ (version 2) to download and build the third-party libraries OpenSees needs (Tcl, HDF5, Eigen and zlib).

The OpenSees repository has a build script for each operating system. You can use to build OpenSees application(s) for you after you have installed all the requirements.

.. list-table::
   :header-rows: 1
   :widths: 20 80

   * - Script
     - Operating system
   * - ``makeWIN.bat``
     - Windows 10 and 11 (run from a Command Prompt)
   * - ``makeMac.sh``
     - macOS (Apple Silicon and Intel)
   * - ``makeUbuntu.sh``
     - Ubuntu and other Debian-based Linux distributions

Each script builds and installs:

* ``OpenSees`` - the Tcl interpreter.
* ``opensees.so`` (``opensees.pyd`` on Windows) - the OpenSeesPy Python module.
* ``OpenSeesSP`` and ``OpenSeesMP`` - the parallel interpreters. These are only built if MPI is installed and you pass the location of a MUMPS build to the script with ``--mumps``.

The steps are: install the requirements for your operating system, create a folder to build in, optionally build MUMPS, obtain the OpenSees source code, then run the script.

.. note::

   The commands in this chapter are typed in a terminal. On Windows use a **Command Prompt** (type **cmd** in the Windows search), not PowerShell. On macOS use the **Terminal** application.

Requirements and Building
*************************

Select your operating system.

.. tabs::

   .. tab:: Windows

      **1. Install the requirements**

      Install the following, in this order:

      a. **Microsoft Visual Studio.** The free `Community Edition <https://visualstudio.microsoft.com/vs/>`_ works. In the Visual Studio Installer, select the **Desktop development with C++** workload. This provides the C/C++ compiler, CMake and Ninja.

      b. **Intel oneAPI toolkits.** From Intel's `oneAPI <https://www.intel.com/content/www/us/en/developer/tools/oneapi/toolkits.html>`_ page install:

         * the `Base Toolkit <https://www.intel.com/content/www/us/en/developer/tools/oneapi/base-toolkit-download.html>`_, for the **Math Kernel Library (MKL)**.
         * the `HPC Toolkit <https://www.intel.com/content/www/us/en/developer/tools/oneapi/hpc-toolkit-download.html>`_, for the **Fortran compiler** (``ifx``) and **Intel MPI**.

         .. warning::

            Install oneAPI **after** Visual Studio, and keep the Visual Studio integration enabled when asked. If they are installed in the other order, the build fails because no Fortran compiler is found.

         .. note::

            You do not need an Intel account. After pressing Download, choose **Continue as Guest**.

      c. **Git**, from `<https://gitforwindows.org/>`_.

      d. **Python**, from `<https://www.python.org/downloads/windows/>`_.

      e. **A Python virtual environment.** We strongly recommend installing Conan, and building OpenSeesPy, inside a Python virtual environment. A virtual environment is a private copy of Python with its own packages. Installing Conan into your main Python can change packages that other Python software relies on; inside a virtual environment it cannot. Using one for each project is good practice. Keep them together in a folder such as ``%USERPROFILE%\python_env``. To create one named ``opensees``:

         .. code-block:: bat

            mkdir %USERPROFILE%\python_env
            python -m venv %USERPROFILE%\python_env\opensees

         Then activate it:

         .. code-block:: bat

            %USERPROFILE%\python_env\opensees\Scripts\activate.bat

         Your prompt now starts with ``(opensees)``, and ``python`` and ``pip`` refer to the virtual environment. The activation only lasts for the current Command Prompt, so run the ``activate.bat`` command again in every new Command Prompt you build OpenSees from. Type ``deactivate`` to leave the environment.

         .. note::

            OpenSeesPy is built against the Python that is active when the build script runs, so use this same virtual environment when you run OpenSeesPy.

      f. **Conan 2**, the package manager, installed with pip into the active virtual environment:

         .. code-block:: bat

            python -m pip install conan

      **2. Create a folder to build in**

      Open a new Command Prompt, activate your virtual environment, and create and move into a folder that will hold OpenSees and the libraries it depends on. Any folder will do; here it is ``%USERPROFILE%\opensees_build``:

      .. code-block:: bat

         %USERPROFILE%\python_env\opensees\Scripts\activate.bat
         mkdir %USERPROFILE%\opensees_build
         cd %USERPROFILE%\opensees_build

      Type the remaining commands in this Command Prompt.

      **3. Optional: build MUMPS (for OpenSeesSP and OpenSeesMP)**

      MUMPS is the parallel solver used by OpenSeesSP and OpenSeesMP. Skip this step if you only need ``OpenSees`` and OpenSeesPy. From the build folder, clone and build it:

      .. code-block:: bat

         git clone https://github.com/OpenSees/mumps.git
         cd mumps
         call "C:\Program Files (x86)\Intel\oneAPI\setvars.bat" intel64
         cmake -S . -B build -G Ninja -Darith=d -DCMAKE_Fortran_COMPILER=ifx -DCMAKE_MSVC_RUNTIME_LIBRARY=MultiThreaded
         cmake --build build --parallel
         cd ..

      **4. Obtain the OpenSees source code**

      From the build folder, clone the OpenSees repository with Git:

      .. code-block:: bat

         git clone https://github.com/OpenSees/OpenSees.git

      This creates a folder named ``OpenSees`` next to ``mumps``. To get later updates, type ``git pull`` from inside that folder.

      If you plan on contributing code to OpenSees, first fork the repository on GitHub and clone your fork instead, replacing ``YOUR_USER_NAME`` with your GitHub user name. See :ref:`contribute` for how to keep your fork up to date and submit changes.

      .. code-block:: bat

         git clone https://github.com/YOUR_USER_NAME/OpenSees.git

      **5. Build OpenSees**

      Move into the ``OpenSees`` folder and run the build script:

      .. code-block:: bat

         cd OpenSees
         makeWIN.bat

      or, to also build OpenSeesSP and OpenSeesMP:

      .. code-block:: bat

         makeWIN.bat --mumps ..\mumps\build

      The script sets up the Intel oneAPI environment, checks that ``conan``, ``cmake``, ``ninja`` and ``ifx`` can be found, and then builds and installs everything. It also copies ``libiomp5md.dll`` (the Intel OpenMP runtime) next to the programs, as they will not start without it.

      The results are installed in ``%USERPROFILE%\bin\OpenSeesLatest``. The build files are in ``build\Release``.

   .. tab:: macOS

      **1. Install the requirements**

      a. **Xcode Command Line Tools.** These provide the C/C++ compiler (AppleClang) and Git:

         .. code-block:: bash

            xcode-select --install

         If you are told they are already installed, carry on. If the compiler stops working after a macOS update, reinstall them:

         .. code-block:: bash

            sudo rm -rf /Library/Developer/CommandLineTools
            sudo xcode-select --install

      b. **Homebrew**, the macOS package manager, from `<https://brew.sh>`_:

         .. code-block:: bash

            /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

      c. **CMake, the Fortran compiler and the OpenMP library**, from Homebrew. The ``gcc`` package provides ``gfortran``:

         .. code-block:: bash

            brew install cmake gcc libomp

      d. **Python.** Install it from `<https://www.python.org/downloads/macos/>`_, or use the ``python3`` that comes with the Xcode Command Line Tools. Do not use Homebrew's Python.

      e. **A Python virtual environment.** We strongly recommend installing Conan, and building OpenSeesPy, inside a Python virtual environment. A virtual environment is a private copy of Python with its own packages, so nothing you install for OpenSees can break, or be broken by, other Python software on your Mac. Using one for each project is good practice. Keep them together in a folder such as ``$HOME/python_env``. To create one named ``opensees``:

         .. code-block:: bash

            mkdir -p $HOME/python_env
            python3 -m venv $HOME/python_env/opensees

         Then activate it:

         .. code-block:: bash

            source $HOME/python_env/opensees/bin/activate

         Your prompt now starts with ``(opensees)``, and ``python3`` and ``pip`` refer to the virtual environment. The activation only lasts for the current terminal, so run the ``source`` command again in every new terminal you build OpenSees from. Type ``deactivate`` to leave the environment.

         .. note::

            OpenSeesPy is built against the Python that is active when the build script runs, so use this same virtual environment when you run OpenSeesPy.

      f. **Conan 2**, the package manager, installed with pip into the active virtual environment:

         .. code-block:: bash

            python3 -m pip install conan

      **2. Create a folder to build in**

      Open a new Terminal, activate your virtual environment, and create and move into a folder that will hold OpenSees and the libraries it depends on. Any folder will do; here it is ``$HOME/opensees_build``:

      .. code-block:: bash

         source $HOME/python_env/opensees/bin/activate
         mkdir -p $HOME/opensees_build
         cd $HOME/opensees_build

      Type the remaining commands in this Terminal.

      **3. Optional: build MUMPS (for OpenSeesSP and OpenSeesMP)**

      MUMPS is the parallel solver used by OpenSeesSP and OpenSeesMP. Skip this step if you only need ``OpenSees`` and OpenSeesPy. From the build folder, install MPI and ScaLAPACK, then clone and build MUMPS:

      .. code-block:: bash

         brew install open-mpi scalapack
         git clone https://github.com/OpenSees/mumps.git
         cd mumps
         cmake -S . -B build -Darith=d
         cmake --build build --parallel
         cd ..

      **4. Obtain the OpenSees source code**

      From the build folder, clone the OpenSees repository with Git:

      .. code-block:: bash

         git clone https://github.com/OpenSees/OpenSees.git

      This creates a folder named ``OpenSees`` next to ``mumps``. To get later updates, type ``git pull`` from inside that folder.

      If you plan on contributing code to OpenSees, first fork the repository on GitHub and clone your fork instead, replacing ``YOUR_USER_NAME`` with your GitHub user name. See :ref:`contribute` for how to keep your fork up to date and submit changes.

      .. code-block:: bash

         git clone https://github.com/YOUR_USER_NAME/OpenSees.git

      **5. Build OpenSees**

      Move into the ``OpenSees`` folder and run the build script:

      .. code-block:: bash

         cd OpenSees
         ./makeMac.sh

      or, to also build OpenSeesSP and OpenSeesMP:

      .. code-block:: bash

         ./makeMac.sh --mumps ../mumps/build

      This builds for the architecture of your Mac using the Conan ``default`` profile, which the script creates if you don't have one. The results are installed in ``$HOME/bin/OpenSeesLatest``. The build files are in ``build``.

      **Building for a specific architecture**

      The ``--arch arm64`` or ``--arch x86_64`` option builds for that architecture. Use it to make an Intel (x86_64) build on an Apple Silicon Mac, or to keep builds for both architectures side by side:

      .. code-block:: bash

         ./makeMac.sh --arch arm64

      The build files then go in ``build_<arch>`` and the results in ``$HOME/bin/OpenSeesLatest_<arch>``. This option needs a Conan profile named ``macos-arm64`` or ``macos-x86_64-gcc`` in ``~/.conan2/profiles``. For example, ``macos-arm64`` contains:

      .. code-block:: ini

         [settings]
         arch=armv8
         build_type=Release
         compiler=apple-clang
         compiler.cppstd=gnu17
         compiler.libcxx=libc++
         compiler.version=16
         os=Macos
         os.version=13.0

         [conf]
         tools.build:compiler_executables={"c": "clang", "cpp": "clang++", "fortran": "gfortran"}

      Set ``compiler.version`` to the major version shown by ``clang --version``. The ``x86_64`` build uses gcc 15 and gfortran from an Intel (Rosetta) Homebrew install in ``/usr/local/bin``.

   .. tab:: Ubuntu

      **1. Install the requirements**

      a. **Compilers, CMake, Python and LAPACK**, from apt:

         .. code-block:: bash

            sudo apt update
            sudo apt install -y git cmake gcc g++ gfortran python3-dev python3-venv liblapack-dev

      b. **A Python virtual environment.** We strongly recommend installing Conan, and building OpenSeesPy, inside a Python virtual environment. A virtual environment is a private copy of Python with its own packages. Installing Conan into the system Python can change packages that Ubuntu and other Python software rely on; inside a virtual environment it cannot. Using one for each project is good practice. Keep them together in a folder such as ``$HOME/python_env``. To create one named ``opensees``:

         .. code-block:: bash

            mkdir -p $HOME/python_env
            python3 -m venv $HOME/python_env/opensees

         Then activate it:

         .. code-block:: bash

            source $HOME/python_env/opensees/bin/activate

         Your prompt now starts with ``(opensees)``, and ``python3`` and ``pip`` refer to the virtual environment. The activation only lasts for the current terminal, so run the ``source`` command again in every new terminal you build OpenSees from. Type ``deactivate`` to leave the environment.

         .. note::

            OpenSeesPy is built against the Python that is active when the build script runs, so use this same virtual environment when you run OpenSeesPy.

      c. **Conan 2**, the package manager, installed with pip into the active virtual environment:

         .. code-block:: bash

            python3 -m pip install conan

      **2. Create a folder to build in**

      Open a new terminal, activate your virtual environment, and create and move into a folder that will hold OpenSees and the libraries it depends on. Any folder will do; here it is ``$HOME/opensees_build``:

      .. code-block:: bash

         source $HOME/python_env/opensees/bin/activate
         mkdir -p $HOME/opensees_build
         cd $HOME/opensees_build

      Type the remaining commands in this terminal.

      **3. Optional: build MUMPS (for OpenSeesSP and OpenSeesMP)**

      MUMPS is the parallel solver used by OpenSeesSP and OpenSeesMP. Skip this step if you only need ``OpenSees`` and OpenSeesPy. From the build folder, install MPI and ScaLAPACK, then clone and build MUMPS:

      .. code-block:: bash

         sudo apt install -y libopenmpi-dev libscalapack-openmpi-dev
         git clone https://github.com/OpenSees/mumps.git
         cd mumps
         cmake -S . -B build -Darith=d
         cmake --build build --parallel
         cd ..

      **4. Obtain the OpenSees source code**

      From the build folder, clone the OpenSees repository with Git:

      .. code-block:: bash

         git clone https://github.com/OpenSees/OpenSees.git

      This creates a folder named ``OpenSees`` next to ``mumps``. To get later updates, type ``git pull`` from inside that folder.

      If you plan on contributing code to OpenSees, first fork the repository on GitHub and clone your fork instead, replacing ``YOUR_USER_NAME`` with your GitHub user name. See :ref:`contribute` for how to keep your fork up to date and submit changes.

      .. code-block:: bash

         git clone https://github.com/YOUR_USER_NAME/OpenSees.git

      **5. Build OpenSees**

      Move into the ``OpenSees`` folder and run the build script:

      .. code-block:: bash

         cd OpenSees
         ./makeUbuntu.sh

      or, to also build OpenSeesSP and OpenSeesMP:

      .. code-block:: bash

         ./makeUbuntu.sh --mumps ../mumps/build

      The results are installed in ``$HOME/bin/OpenSees``. The build files are in ``build``.

Script Options
**************

All three scripts take the same options:

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Option
     - Description
   * - ``--mumps <dir>``
     - The MUMPS build folder. Required, together with MPI, to build OpenSeesSP and OpenSeesMP.
   * - ``--prefix <dir>``
     - The folder to install into. The default is shown in the tab for your operating system.
   * - ``--jobs <n>``
     - The number of files to compile at the same time. The default is the number of cores on your computer.
   * - ``--no-clean``
     - Keep the existing build folder. By default it is deleted and everything is rebuilt. Use this option after changing source code to recompile only what changed. The build folder is the ``build`` subfolder inside the ``OpenSees`` folder (``build\Release`` on Windows), not the folder holding ``mumps`` and ``OpenSees`` (``$HOME/opensees_build`` in the instructions above).
   * - ``--arch <arm64|x86_64>``
     - macOS only. Build for the given architecture (see the macOS tab).
   * - ``-h``, ``--help``
     - List the options.

Using What You Built
********************

Unless you gave a different folder with ``--prefix``, the scripts install into:

.. list-table::
   :header-rows: 1
   :widths: 25 75

   * - Operating system
     - Install folder
   * - Windows
     - ``%USERPROFILE%\bin\OpenSeesLatest``
   * - macOS
     - ``$HOME/bin/OpenSeesLatest`` (``$HOME/bin/OpenSeesLatest_<arch>`` with ``--arch``)
   * - Ubuntu
     - ``$HOME/bin/OpenSees``

The install folder contains:

.. code-block:: none

   bin/
      OpenSees            Tcl interpreter (OpenSees.exe on Windows)
      OpenSeesSP          if built with --mumps
      OpenSeesMP          if built with --mumps
      opensees.so         Python module (opensees.pyd on Windows)
      libiomp5md.dll      Windows only
   library/
      init.tcl            Tcl startup file

Keep the ``bin`` and ``library`` folders together. ``OpenSees`` looks for ``library`` next to ``bin`` when it starts.

**Tcl:** run ``bin/OpenSees model.tcl``, or add the ``bin`` folder to your ``PATH`` as described in :doc:`../user/install`.

**Python:** OpenSeesPy is imported as ``opensees``. To use the module you built, activate the virtual environment you built it with, then add the ``bin`` folder to the ``PYTHONPATH`` environment variable. On macOS and Linux:

.. code-block:: bash

   source $HOME/python_env/opensees/bin/activate
   export PYTHONPATH=$HOME/bin/OpenSeesLatest/bin:$PYTHONPATH
   python3 -c "import opensees; print(opensees.version())"

On Windows, add the ``bin`` folder to ``PYTHONPATH`` in **Edit the system environment variables**.

.. warning::

   The module only works with the Python it was built against. Using any other Python causes an import error or a crash. The ``cmake`` output near the start of the build shows which Python was used.

To use your build in place of an installed ``openseespy`` package instead, find the module the package uses:

.. code-block:: python

   import opensees, inspect
   print(inspect.getfile(opensees))

Rename that file to keep it as a backup, then copy your ``opensees.so`` (or ``opensees.pyd``) into the same folder.

What the Scripts Do
*******************

You don't need this section to build OpenSees. It is for developers who want to run the steps by hand or change them. Leaving out the platform-specific settings, each script runs:

.. code-block:: bash

   # 1. download and build the third-party libraries, and write a CMake toolchain file
   conan install . --output-folder=build --build=missing -s build_type=Release

   # 2. configure (add -DMUMPS_DIR=<absolute path> for OpenSeesSP & OpenSeesMP)
   cmake -S . -B build -DCMAKE_BUILD_TYPE=Release \
         -DCMAKE_TOOLCHAIN_FILE=build/build/Release/generators/conan_toolchain.cmake

   # 3. compile
   cmake --build build --parallel
   cmake --build build --target OpenSeesPy --parallel

   # 4. install
   cmake --install build --prefix $HOME/bin/OpenSeesLatest

``makeWIN.bat`` uses ``build\Release`` as its build folder and also passes the Ninja generator, the ``ifx`` Fortran compiler and the static MKL settings. Read the script for the details.

After the first build, you can recompile a single program from the build folder you already have. For example:

.. code-block:: bash

   cmake --build build --target OpenSees --parallel

Troubleshooting
***************

* **conan profile not found.** The scripts create the ``default`` Conan profile if it is missing. The macOS ``--arch`` option needs the profiles described in the macOS tab.

* **Compatibility with CMake < 3.5 has been removed.** Some Conan recipes are too old for CMake 4. The scripts set ``CMAKE_ARGS=-DCMAKE_POLICY_VERSION_MINIMUM=3.5`` to allow them. If you run ``conan install`` by hand, set the same environment variable first.

* **No Fortran compiler found (Windows).** Intel oneAPI was installed before Visual Studio, or without the Visual Studio integration. Reinstall oneAPI.

* **"DLL load failed" when importing opensees (Windows).** ``libiomp5md.dll`` must be in the same folder as ``opensees.pyd``. The script copies it there, so this usually means the module was copied somewhere else without it.

* **Compile errors in nataf_gsa (macOS).** The OpenMP library is missing. Install it with ``brew install libomp``.

* **Python crashes or cannot import opensees.** The module is being loaded by a different Python from the one it was built against. See the warning in `Using What You Built`_.
