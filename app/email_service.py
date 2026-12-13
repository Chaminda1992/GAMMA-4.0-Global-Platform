"""Email adapter placeholder. Connect an email provider before production use."""

def send_verification_email(email: str, token: str) -> None:
    # TODO: Send a secure HTTPS link through a transactional email provider.
    # Never log verification tokens or send them in plaintext outside development.
    print(f"[DEV ONLY] Verification token for {email}: {token}")

def send_password_reset_email(email: str, token: str) -> None:
    # TODO: Send a single-use, short-lived reset link through an email provider.
    print(f"[DEV ONLY] Password reset token for {email}: {token}")
