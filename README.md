python-lirc (fork for pifacecad)
================================

This is a fork of [tompreston/python-lirc](https://github.com/tompreston/python-lirc),
the Python 3 bindings for the LIRC client library, originally by Thomas Preston.
The upstream project has been archived. It is kept alive here so the
infra-red remote support in [pifacecad](https://github.com/Trotter73/pifacecad)
(`pifacecad.IREventListener`) keeps working on current systems. Nothing about
the Python API has changed, so any other program that uses `import lirc` should
carry on working too.

What is different from upstream:

- **It builds on current Python and LIRC.** The version on PyPI was generated
  with Cython 0.24.1 and fails to compile on Python 3.13, and the kernel header
  path it used no longer exists. This fork builds with Cython 3 and takes the
  constants from `<linux/lirc.h>`.
- **Python 3.7 or newer only.** Python 2 support has been dropped.
- **It is installed from GitHub, not PyPI.** The `python-lirc` and `python3-lirc`
  packages on PyPI are the old upstream releases. The unrelated `lirc` package
  on PyPI is a different library and is *not* what pifacecad needs.

Built on Python 3.13 (Raspberry Pi OS Trixie, 32-bit) and tested with a real
IR remote on a PiFace CAD, with `lircd` reading kernel-decoded key events (the
`devinput` driver): `lirc.init()` and `lirc.nextcode()` return the configured
strings for button presses.

Do you need it? Since Linux 4.18 IR is handled in-kernel and events appear like
keyboard input, so new projects are better off with `ir-keytable` from
v4l-utils (see
[this upstream note](https://github.com/tompreston/python-lirc/issues/28#issuecomment-712454662)).
You only need this module for programs that still use the LIRC daemon, such as
pifacecad's IR listener.

Install
=======

Install the build tools and the LIRC development files first (Raspberry Pi OS
and Debian; Cython is fetched by pip as part of the build):

    sudo apt install gcc python3-dev liblirc-dev

Then install straight from GitHub:

    sudo pip3 install git+https://github.com/Trotter73/python-lirc

If pip refuses with an "externally-managed-environment" error, use a virtual
environment, or remove `/usr/lib/python3.*/EXTERNALLY-MANAGED` on a Pi that
only runs one application.

To update to the latest commit, add `--upgrade --force-reinstall --no-deps`.

With pifacecad
--------------

pifacecad has an optional `ir` extra that pulls this fork in for you:

    sudo pip3 install "pifacecad[ir] @ git+https://github.com/Trotter73/pifacecad"

You will also need the LIRC daemon and a working receiver configuration
(`sudo apt install lirc`), then the `lircrc` file described below.

Configure
=========

You need a valid [lircrc configuration file](http://www.lirc.org/html/configure.html#lircrc_format). For example:

    $ cat ~/.lircrc
    begin
      button = 1          # what button is pressed on the remote
      prog = myprogram    # program to handle this command
      config = one, horse # configs are given to program as list
    end

    begin
      button = 2
      prog = myprogram
      config = two
    end

Use
===

    $ python3
    >>> import lirc
    >>> sockid = lirc.init("myprogram")
    >>> lirc.nextcode()  # press 1 on remote after this
    ['one', 'horse']
    >>> lirc.deinit()

Load custom configurations with:

    >>> sockid = lirc.init("myprogram", "mylircrc")
    >>> lirc.load_config_file("another-config-file") # subsequent configs

Set whether `nextcode` blocks or not with:

    >>> sockid = lirc.init("myprogram", blocking=False)
    >>> lirc.set_blocking(True, sockid)  # or this

Development
===========
1. Install the build tools as above (`gcc`, `python3-dev`, `liblirc-dev`).
2. Make changes to `lirc/lirc.pyx`.
3. Build and install it with `pip3 install .`, or just compile it with
   `python3 setup.py build`.
4. Test with `python3 tests/tests.py` (this needs a running LIRC daemon).

Licence
=======

GPLv3 or later, as upstream. See `COPYING`.
