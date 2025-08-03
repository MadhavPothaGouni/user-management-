def validate_user_data(data):
    if not data:
        return False, "Missing user data"
    if 'name' not in data or 'email' not in data or 'password' not in data:
        return False, "Missing fields: name, email, password"
    return True, ""

def validate_login_data(data):
    if not data:
        return False, "Missing login data"
    if 'email' not in data or 'password' not in data:
        return False, "Missing fields: email, password"
    return True, ""
