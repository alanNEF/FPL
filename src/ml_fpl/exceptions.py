"""Project-specific exceptions that provide actionable failures to callers."""


class MLFplError(Exception):
    """Base exception for expected ML FPL failures."""


class ConfigurationError(MLFplError):
    """Raised when configuration is missing, malformed, or inconsistent."""


class DataValidationError(MLFplError):
    """Raised when data violates a declared invariant."""
