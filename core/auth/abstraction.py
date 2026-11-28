from abc import ABC, abstractmethod
from typing import Any

from ...core.um.user.entity import UserEntity
from .entity import (
    AuthEntity,
    LoginEntity, 
    RegisterEntity,
    ForgotPasswordEntity, 
    ResetPasswordEntity
)


class IRegisterValidator(ABC):
    @abstractmethod
    def validate(self, data: Any) -> RegisterEntity: ...

class ILoginValidator(ABC):
    @abstractmethod
    def validate(self, data: Any) -> LoginEntity: ...


class IForgotPasswordValidator(ABC):
    @abstractmethod
    def validate(self, data: Any) -> ForgotPasswordEntity: ...


class IResetPasswordValidator(ABC):
    @abstractmethod
    def validate(self, data: Any) -> ResetPasswordEntity: ...


class IAuthService(ABC):
    @abstractmethod
    def register(self, validated: RegisterEntity) -> tuple[AuthEntity, str]: ...

    @abstractmethod
    def login(self, validated: LoginEntity) -> tuple[AuthEntity, str]: ...

    @abstractmethod
    def logout(self, auth: AuthEntity) -> bool: ...

    def forgot_password(self, validated: ForgotPasswordEntity) -> tuple[AuthEntity, str]: ...

    def reset_password(self, validated: ResetPasswordEntity) -> bool: ...
    
    def admin_login(self, validated: LoginEntity) -> tuple[AuthEntity, str]: ...
    