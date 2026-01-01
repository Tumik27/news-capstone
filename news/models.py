from django.contrib.auth.models import AbstractUser
from django.db import models


class Publisher(models.Model):
    name = models.CharField(max_length=255, unique=True)

    def __str__(self) -> str:
        return self.name


class User(AbstractUser):
    class Role(models.TextChoices):
        READER = "READER", "Reader"
        EDITOR = "EDITOR", "Editor"
        JOURNALIST = "JOURNALIST", "Journalist"

    role = models.CharField(max_length=20, choices=Role.choices)

    # Reader fields: subscriptions to publishers and journalists
    subscribed_publishers = models.ManyToManyField(
        Publisher,
        blank=True,
        related_name="subscribers",
    )
    subscribed_journalists = models.ManyToManyField(
        "self",
        blank=True,
        symmetrical=False,
        related_name="journalist_subscribers",
    )

    # Journalist fields: independent publications
    independent_articles = models.ManyToManyField(
        "Article",
        blank=True,
        related_name="independent_authors",
    )


class Article(models.Model):
    title = models.CharField(max_length=255)
    content = models.TextField()

    publisher = models.ForeignKey(
        Publisher,
        on_delete=models.CASCADE,
        related_name="articles",
        null=True,
        blank=True,
    )

    journalist = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        related_name="articles",
        null=True,
        blank=True,
    )

    approved = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return self.title
