from werkzeug.exceptions import NotFound, Unauthorized, UnprocessableEntity


from ...libs.abstraction import IStatelessSessionManager, ICryptography
from ...core.auth.entity import AuthEntity
from ...core.um.user.abstraction import IUserRepository
from ...core.um.user.entity import UserEntity
from .entity import LoginEntity, RegisterEntity
from .abstraction import IAuthService
# from ...core.role.model import Role


class AuthService(IAuthService):
    def __init__(
            self, 
            user_repository: IUserRepository,
            session_manager: IStatelessSessionManager,
            crypto: ICryptography
    ):
        self.user_repository = user_repository
        self.session_manager = session_manager
        self.crypto = crypto
              
    def register(self, validated: RegisterEntity):
        if self.user_repository.get_by_email(validated.email or '') is not None:
            raise UnprocessableEntity('The email has already been taken')
        
        user = self.user_repository.save(
            UserEntity(
                id=None,
                username=validated.username,
                email=validated.email,
                passowrd=self.crypto.encrypt(validated.passowrd or ''),
                full_name=None,
                status=None,
                metadata_=None,
                created_at=None,
                updated_at=None,
                deleted_at=None,
            )
        )
        token = self.session_manager.create_token(user)

        return user, token

    def login(self, validated: LoginEntity):
        user = self.user_repository.get_by_email(
            validated.email or ''
        )

        if (user is None or 
            self.crypto.is_matching(
                validated.password or '', 
                user.passowrd or ''
            ) is False
        ): raise Unauthorized('incorrect email or password')

        token = self.session_manager.create_token(user)

        return user, token

    def logout(self, auth: AuthEntity) -> bool:
        return self.session_manager.revoke_token(auth)