from sqlalchemy import func
from db.helpers import get_db
from db.models.message import Message


class MessageService:
    def get_random_message(self) -> Message | None:
        with get_db() as db:
            return (
              db.query(Message)
              .filter(Message.enabled.is_(True))
              .order_by(func.random())
              .limit(1)
              .one_or_none()
            )

    def create_message(self, data) -> Message:
        with get_db() as db:
            message = Message(
              text=data["text"],
              enabled=data.get("enabled", True)
            )
            db.add(message)
            db.commit()
            db.refresh(message)
            return message

    def update_message(self, data) -> Message | None:
        with get_db() as db:
            message = (
              db.query(Message)
              .filter(Message.id == data["id"])
              .first()
            )
            if not message:
                return None
            if "text" in data:
                message.text = data["text"]
            if "enabled" in data:
                message.enabled = data["enabled"]
            db.commit()
            db.refresh(message)
            return message

    def delete_message(self, id: str) -> bool:
        with get_db() as db:
            message = (
              db.query(Message)
              .filter(Message.id == id)
              .first()
            )
            if not message:
                return False
            db.delete(message)
            db.commit()
            return True


message_service = MessageService()
