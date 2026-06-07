Examples
========

Public page
-----------

This page is public and appears normally in both public and gated builds.

Private page
------------

A private page can be written like this:

.. code-block:: rst

   :private: true

   Advanced Tutorial
   =================

   This content is visible only in the gated build.

Custom metadata key
-------------------

You can use a different metadata key:

.. code-block:: python

   gated_content_private_metadata_key = "gated_only"

Then mark pages like this:

.. code-block:: rst

   :gated_only: true

   Enterprise Guide
   ================

   This content is subscription-only.