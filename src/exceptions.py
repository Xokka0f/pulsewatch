class AlreadyExistsError(Exception):
    def __init__(self, message: str = "Resource already exists"):
        super().__init__(message)
        self.message = message


class NotFoundError(Exception):
    def __init__(self, message: str = "Resource not found"):
        super().__init__(message)
        self.message = message


class PermissionDeniedError(Exception):
    def __init__(self, message: str = "Permission denied"):
        super().__init__(message)
        self.message = message


class InvalidCredentialsError(Exception):
    def __init__(self, message: str = "Invalid credentials"):
        super().__init__(message)
        self.message = message


class LimitExceededError(Exception):
    def __init__(self, message: str = "Limit exceeded"):
        super().__init__(message)
        self.message = message