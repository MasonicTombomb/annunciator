.. index:: document identification, change record

Document identification
=======================

Identification data
-------------------

.. list-table:: Identification data of this manual
   :name: tab-identification
   :widths: 30 70
   :header-rows: 1

   * - Item
     - Value
   * - Title
     - annunciator User Manual
   * - Document number
     - |docnum|
   * - Issue
     - |issue|
   * - Issue date
     - |date|
   * - Applicable software
     - annunciator, version |release|
   * - Applicable environment
     - Python 3.9 or later on Windows, Linux and macOS
   * - Author and issuer
     - Tom Scott
   * - Licence of the software
     - MIT licence
   * - Language
     - English (ASD-STE100 Simplified Technical English, Issue 9)

Change record
-------------

.. list-table:: Change record
   :name: tab-changes
   :widths: 10 20 20 50
   :header-rows: 1

   * - Issue
     - Date
     - Software version
     - Change
   * - 1
     - 2026-11-12
     - 1.0.0
     - First issue.
   * - 2
     - 2026-11-12
     - 1.1.0
     - Added four procedures: :doc:`proc_longrun`, :doc:`proc_runs`,
       :doc:`proc_robust` and :doc:`proc_devtools`. Added the related
       options, commands, formats, messages and terms.
   * - 3
     - 2026-11-13
     - 1.1.1
     - Changed the description of the HTML report in
       :doc:`proc_devtools`. The report now has the style of a printed
       industrial report.
   * - 4
     - 2026-11-20
     - 1.1.4
     - Changed :doc:`installation`: installation from PyPI, from GitHub and
       with conda, the tests for development, the result of
       ``annunciator demo`` and the PDF build on Windows. Added a note
       about the parameters of the called function to the procedure for
       the command ``lint`` in :doc:`proc_devtools`.
   * - 5
     - 2026-11-20
     - 1.1.4
     - New design: the annunciator logo, the panel colours and new
       styles for the HTML form and the PDF form. The figures use the panel
       colours. Added the colours of cautions and notes to
       :doc:`about`, and a step for the logo to :doc:`installation`.
   * - 6
     - 2026-12-03
     - 1.1.5
     - Changed :doc:`proc_log`: the redaction filter also replaces secret
       data in the context data, the text and the traceback of an
       exception. Changed :doc:`ref_formats`: the CSV export adds ``'``
       before a text that a spreadsheet can calculate as a formula.
   * - 7
     - 2026-12-03
     - 1.1.6
     - Changed the applicable software version to 1.1.6. Version 1.1.5 was
       not released. The procedures did not change.
   * - 8
     - 2026-12-03
     - 1.1.7
     - Added the finding type ``changing-key`` to :doc:`proc_devtools`.
       Added the exit status 65 to :doc:`ref_cli`. Added the run status
       ``interrupted`` to :doc:`ref_formats`. Changed :doc:`proc_robust`:
       ``check_finite`` counts a text or ``None`` as a value that is not
       finite.

Applicability
-------------

This issue applies only to version |release| of the software. To find the
version of your software, do this command:

.. code-block:: console

   annunciator --version

If the version is different, use the issue of the manual that applies to
your version.

Copyright and restrictions
--------------------------

Copyright 2026, Tom Scott. The MIT licence applies to the software and to
this manual. The file ``LICENSE`` in the software package contains the text
of the licence.

The software has no warranty. The licence text gives the conditions.

Forms of this manual
--------------------

The manual is available in two forms. The two forms have the same contents.

* The HTML form is for use on a screen. It has a navigation panel, a search
  function and an index.
* The PDF form is for a printed copy. It has a table of contents, a list of
  figures, a list of tables and an index.

The two forms use the same logo and the same colours.
