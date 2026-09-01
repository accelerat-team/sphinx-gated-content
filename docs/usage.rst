Usage
=====

Enable the extension in your Sphinx ``conf.py``:

.. code-block:: python

   import os

   extensions = [
       "sphinx_gated_content",
   ]

   gated_content_public_build = os.getenv("SPHINX_GATED_PUBLIC", "1") == "1"

Mark private pages with reStructuredText metadata:

.. code-block:: rst

   :private: true

   Advanced API
   ============

   This page is subscription-only.

Public builds
-------------

In public builds, private pages remain part of the documentation structure, but
their content is replaced with a placeholder.

.. code-block:: bash

   SPHINX_GATED_PUBLIC=1 sphinx-build -b html docs docs/_build/public

Gated builds
-------------

In gated builds, private pages are rendered normally.

.. code-block:: bash

   SPHINX_GATED_PUBLIC=0 sphinx-build -b html docs docs/_build/gated

LaTeX and PDF builds
--------------------

The same public/gated page filtering applies when building LaTeX output. A
TeX distribution is required to compile that output to PDF:

.. code-block:: bash

   SPHINX_GATED_PUBLIC=1 sphinx-build -b latex docs docs/_build/latex
   cd docs/_build/latex && make

HTML-only features such as lock icons do not apply to LaTeX/PDF output.

Configuration
-------------

.. code-block:: python

   gated_content_public_build = True
   gated_content_private_metadata_key = "private"
   gated_content_lock_icon = "🔒"
   gated_content_placeholder = "This page is available with a subscription."