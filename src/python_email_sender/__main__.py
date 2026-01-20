from .email_sender import send_email

def main():
    send_email(
        from_email="crisyss12huang@gmail.com",
        to_email="huanghaiyss@163.com",
        subject="Hello from uv project",
        body="This is a test email sent from my uv project!"
    )

if __name__ == "__main__":
    main()