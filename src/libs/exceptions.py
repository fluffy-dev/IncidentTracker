
class PaginationError(Exception):
    """
    Exception that raises when limit or offset bounds set incorrectly.
    """

class NotFound(Exception):
    """
    Exception that raises when requested resource was not found.
    """