"""Application-specific exceptions and their HTTP status mappings."""


class AppError(Exception):
    """Base class for expected errors that can be returned to API clients."""

    status_code = 500
    code = "application_error"

    def __init__(self, message: str = "An application error occurred") -> None:
        super().__init__(message)
        self.message = message


class BadRequestError(AppError):
    status_code = 400
    code = "bad_request"


class UnauthorizedError(AppError):
    status_code = 401
    code = "unauthorized"


class ForbiddenError(AppError):
    status_code = 403
    code = "forbidden"


class NotFoundError(AppError):
    status_code = 404
    code = "not_found"


class ConflictError(AppError):
    status_code = 409
    code = "conflict"
