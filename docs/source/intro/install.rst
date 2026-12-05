Install Guide
=============

Being a modern Python framework, Pyrogram requires an up to date version of Python to be installed in your system.
We recommend using the latest versions of both Python 3 and pip.


-----

Install Pyrogram
----------------

-   We recommend `uv <https://docs.astral.sh/uv/>`_ to install Pyrogram in a project:

    .. code-block:: text

        $ uv add pyrogrammod tgcrypto

-   or, in an existing environment:

    .. code-block:: text

        $ uv pip install -U pyrogrammod tgcrypto

-   The easiest way to install and upgrade Pyrogram to its latest stable version with **pip**:

    .. code-block:: text

        $ pip3 install -U pyrogrammod

-   or, with :doc:`TgCrypto <../topics/speedups>` as extra requirement (recommended):

    .. code-block:: text

        $ pip3 install -U pyrogrammod tgcrypto

Bleeding Edge
-------------

You can install the development version from the git ``main`` branch using this command:

.. code-block:: text

    $ pip3 install -U https://github.com/pyrogrammod/pyrogrammod/archive/main.zip

Verifying
---------

To verify that Pyrogram is correctly installed, open a Python shell and import it.
If no error shows up you are good to go.

.. parsed-literal::

    >>> import pyrogram
    >>> pyrogram.__version__
    'x.y.z'

.. _`Github repo`: http://github.com/pyrogram/pyrogram
