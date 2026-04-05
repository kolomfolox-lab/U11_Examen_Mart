from django.db.models.signals import post_save
from django.dispatch import receiver
from post.models import Post
from notifications.models import Notification


@receiver(post_save, sender=Post)
def create_post_notification(sender, instance, created, **kwargs):
    if created:
        Notification.objects.create(
            title=f'New Post: {instance.title}',
            content=f'A new post "{instance.title}" has been created.',
            to_user=instance.author,
        )
