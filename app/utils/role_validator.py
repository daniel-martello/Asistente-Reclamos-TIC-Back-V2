from app.domain.user.user_model import Role


def check_if_role_exists(role):
    try:
        Role(role)
    except ValueError:
        return False
    return True