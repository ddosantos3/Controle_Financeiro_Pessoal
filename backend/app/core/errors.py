from dataclasses import dataclass


@dataclass
class AppError(Exception):
    status_code: int
    code: str
    detail: str


def not_found(entity: str) -> AppError:
    return AppError(status_code=404, code="not_found", detail=f"{entity} not found")


def conflict(detail: str) -> AppError:
    return AppError(status_code=409, code="conflict", detail=detail)


def unauthorized(detail: str = "Unauthorized") -> AppError:
    return AppError(status_code=401, code="unauthorized", detail=detail)
