from http import HTTPStatus


class AccountNotFoundError(Exception):
    def __init__(
        self,
        message: str = "Account not found",
        status_code: int = HTTPStatus.NOT_FOUND,
    ) -> None:
        self.message = message
        self.status_code = status_code


class BusinessError(Exception):
    def __init__(
        self,
        message: str = Exception.args,
        status_code: int = HTTPStatus.CONFLICT,
    ) -> None:
        self.message = message
        self.status_code = status_code
