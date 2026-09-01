# Changelog

All notable changes to this project will be documented in this file.

This project follows Semantic Versioning.

## [0.4.0] - 2026-09-01

- Added preliminary support for Latex builds

## [0.3.0] - 2026-06-11

### Added

- Automatically removal of _sources from build folder
- Automatically removal of private page from .inv

## [0.2.0] - 2026-06-10

### Bugfix

- Fixed an issue with disappearing lock icon on current active page

## [0.1.0] - 2026-06-07

### Added

- Mark documentation pages as gated using page metadata:

  ```rst
  :private: true
  ```

- Generate two documentation variants from the same source tree:
  - **Public build**: gated pages are replaced with a configurable placeholder.
  - **Gated build**: all pages are rendered normally.

- Configurable placeholder text for gated pages.

- Configurable metadata key used to identify gated content.

- Configurable lock icon for gated pages.

- Removal of gated page content from public HTML output.

- Removal of gated page content from the generated search index.

- Sidebar lock indicators for supported themes.

### Supported themes

- Alabaster
- Read the Docs Theme (`sphinx_rtd_theme`)
- Shibuya

### Tested with

- Python 3.9+
- Sphinx 7+