import bcrypt

def hashed_password(password: str) -> str:
    return bcrypt.hashpw(password.encode(), salt=bcrypt.gensalt(rounds=12)).decode()

def verify_password(plain_pw: str, stored_pw: str) -> bool:
    return bcrypt.checkpw(password=plain_pw.encode(),hashed_password=stored_pw.encode())