class AppBaseException(Exception):
    status_code: int = 500
    error_code: str = "APP_ERROR"
    message: str = "Application error"

    def __init__(self, message: str | None = None) -> None:
        if message is not None:
            self.message = message
        super().__init__(self.message)


class CustomExceptionA(AppBaseException):
    status_code = 400
    error_code = "CUSTOM_EXCEPTION_A"
    message = "Condition for CustomExceptionA is not satisfied"


class CustomExceptionB(AppBaseException):
    status_code = 404
    error_code = "CUSTOM_EXCEPTION_B"
    message = "Requested resource was not found"
