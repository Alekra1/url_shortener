import secrets
import string


def generate_url(lenght: int = 7) -> str:
    available_characters = string.ascii_letters + string.digits
    return "".join(secrets.choice(available_characters) for _ in range(lenght))
