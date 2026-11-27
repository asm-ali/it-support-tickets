from django.db import models


class Ticket(models.Model):
    class Priority(models.TextChoices):
        LOW = "low", "Төмен"
        MEDIUM = "medium", "Орташа"
        HIGH = "high", "Жоғары"

    class Status(models.TextChoices):
        NEW = "new", "Жаңа"
        IN_PROGRESS = "in_progress", "Орындалуда"
        DONE = "done", "Аяқталды"

    title = models.CharField(max_length=200)
    description = models.TextField()
    priority = models.CharField(
        max_length=10, choices=Priority.choices, default=Priority.MEDIUM
    )
    status = models.CharField(
        max_length=20, choices=Status.choices, default=Status.NEW
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"#{self.pk} {self.title}"
