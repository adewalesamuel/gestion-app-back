from os import environ
from environs import Env

env = Env()
env.read_env()

app = {
    'API_PREFIX': environ.get('APP_API_PREFIX', '/api')
}

db = {
    'HOST': environ.get('DB_HOST', ''),
    'USERNAME': environ.get('USERNAME', ''),
    'PASSWORD': environ.get('PASSWORD', ''),
    'DATABASE': environ.get('DATABASE', ''),
}

mail = {
    'FROM': environ.get('MAIL_FROM', '')
}

jwt = {
    'SECRET_KEY': environ.get('JWT_SECRET_KEY', 'secret'),
    'EXPIRATION_DAYS': float(environ.get('JWT_EXPIRATION_DAYS', 3))
}