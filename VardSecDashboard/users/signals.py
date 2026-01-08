from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import TestResult, TrainingProgress

@receiver(post_save, sender=TestResult)
def log_test_result(sender, instance, **kwargs):
    log_entry = f"User {instance.user.username} completed a test with score {instance.score}."
    print(log_entry)

@receiver(post_save, sender=TrainingProgress)
def log_training_progress(sender, instance, **kwargs):
    log_entry = f"User {instance.user.username} completed {instance.completed_percent}% of the training."
    print(log_entry)
