"""Constants used by sphinx-gated-content."""

# Configuration variables used to control the configuration of this extension
CONFIG_PUBLIC_BUILD = "gated_content_public_build"
CONFIG_PRIVATE_METADATA_KEY = "gated_content_private_metadata_key"
CONFIG_LOCK_ICON = "gated_content_lock_icon"
CONFIG_PLACEHOLDER = "gated_content_placeholder"

# Default values assigned to configuration variables
DEFAULT_PUBLIC_BUILD = True
DEFAULT_PRIVATE_METADATA_KEY = "private"
DEFAULT_LOCK_ICON = "🔒"
DEFAULT_PLACEHOLDER = "This page is available with a subscription."

# Miscellaneous
PRIVATE_PAGES_ATTR = "gated_content_private_pages"
DEFAULT_FALLBACK_TITLE = "Gated content"