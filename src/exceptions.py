class AlreadyExistsError(Exception):
    def __init__(self, message: str):
        super().__init__(message)
        self.message = message


class NotFoundError(Exception):
    def __init__(self, message: str):
        super().__init__(message)
        self.message = message


class PermissionDeniedError(Exception):
    def __init__(self, message: str):
        super().__init__(message)
        self.message = message


class InvalidCredentialsError(Exception):
    def __init__(self, message: str):
        super().__init__(message)
        self.message = message