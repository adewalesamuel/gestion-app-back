import random
import string

def get_random_string(length = 10):
    letters = string.ascii_uppercase + string.digits
    result_str = ''.join(random.choice(letters) for i in range(length))
    return result_str

def has_bearer_token(authorization_header: str) -> bool:
    if (authorization_header is None): return False
    return (
        ('Bearer' in authorization_header or 
        'bearer' in authorization_header) and 
        len(authorization_header.split(' ')) > 1)

def get_bearer_token(authorization_header: str) -> str | None:
    if (has_bearer_token(authorization_header) is False): return None
    return authorization_header.split(' ')[1]