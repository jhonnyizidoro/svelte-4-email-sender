import asyncio
from email import message_from_string
from uuid import UUID

import aiosmtplib
from celery import Celery
from sqlalchemy import update

from config import settings
from db import async_session
from models import Email, EmailStatus

EVENTS = {
    "SEND_EMAIL": "SEND_EMAIL",
}

app = Celery(broker=str(settings.celery_broker_url))


async def _send_email(email_id: UUID, message: str) -> None:
    status = EmailStatus.FAILED
    try:
        await aiosmtplib.send(
            message_from_string(message),
            hostname=settings.smtp_host,
            port=settings.smtp_port,
            use_tls=False,
            start_tls=False,
        )
        status = EmailStatus.SENT
    finally:
        async with async_session.begin() as session:
            await session.execute(update(Email).where(Email.id == email_id).values(status=status))


# Consumer
@app.task(name=EVENTS["SEND_EMAIL"])
def send_email(email_id: str, message: str) -> None:
    # Celery does not await async tasks
    asyncio.run(_send_email(UUID(email_id), message))
