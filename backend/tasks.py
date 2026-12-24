from asyncio import to_thread

from celery import Celery

EVENTS = {
    "SEND_EMAIL": "SEND_EMAIL",
}

app = Celery()


# Producer
async def add_email_to_queue() -> None:
    await to_thread(app.send_task, EVENTS["SEND_EMAIL"], args=[])
    return None


# Consumer
@app.task(name=EVENTS["SEND_EMAIL"])
def check_monitor(monitor_id: str) -> None:
    # TODO: send email
    return None
