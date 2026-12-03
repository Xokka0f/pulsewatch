class AlreadyExistsError(Exception):
    def __init__(self, message: str):
        super().__init__(message)
        self.message = message


class NotFoundError(Exception):
    def __init__(self, message: str):
        super().__init__(message)
        self.message = message


class PermissionDeniedError(Exception):
    def __init__(self, *args):
        super().__init__(*args)
        self.message = self.message


class InvalidCredentialsError(Exception):
    def __init__(self, *args):
        super().__init__(*args)
        self.message = self.message