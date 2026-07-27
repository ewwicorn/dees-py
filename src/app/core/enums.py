import enum

class UserRole(str, enum.Enum):
    admin = "admin"
    teacher = "teacher"
    student = "student"

class MessageType(str, enum.Enum):
    text = "text"
    image = "image"
    video = "video"
    file = "file"
    poll = "poll"
    task = "task"