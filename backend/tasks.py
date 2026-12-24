from asyncio import to_thread

from celery import Celery

from config import settings

EVENTS = {
    "SEND_EMAIL": "SEND_EMAIL",
}

app = Celery(broker=str(settings.celery_broker_url))


# Producer
async def add_email_to_queue() -> None:
    await to_thread(app.send_task, EVENTS["SEND_EMAIL"], args=[])
    return None


# Consumer
@app.task(name=EVENTS["SEND_EMAIL"])
def send_email() -> None:
    # TODO: send email
    return None
