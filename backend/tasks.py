import asyncio
from email import message_from_string

import aiosmtplib
from celery import Celery

from config import settings

EVENTS = {
    "SEND_EMAIL": "SEND_EMAIL",
}

app = Celery(broker=str(settings.celery_broker_url))


# Consumer
@app.task(name=EVENTS["SEND_EMAIL"])
def send_email(message: str) -> None:
    # Celery does not await async tasks
    asyncio.run(
        aiosmtplib.send(
            message_from_string(message),
            hostname=settings.smtp_host,
            port=settings.smtp_port,
            use_tls=False,
            start_tls=False,
        )
    )
