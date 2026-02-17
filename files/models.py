from django.db import models
import random
import string


def generate_access_code():
    """Generate a random 4-digit access code"""
    return ''.join(random.choices(string.digits, k=4))


class SharedItem(models.Model):
    ITEM_TYPES = [
        ('file', 'File'),
        ('photo', 'Photo'),
        ('url', 'URL'),
    ]
    
    item_type = models.CharField(max_length=10, choices=ITEM_TYPES)
    file = models.FileField(upload_to='uploads/', blank=True, null=True)
    url = models.URLField(blank=True, null=True)
    access_code = models.CharField(max_length=4, default=generate_access_code, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    original_filename = models.CharField(max_length=255, blank=True)
    
    creator_ip = models.CharField(max_length=15, blank=True, null=True)
    
    def __str__(self):
        return f"{self.item_type} - {self.access_code}"
    
    def is_expired(self):

        """Check if the shared item is older than 2 days"""
        from django.utils import timezone
        from datetime import timedelta
        return timezone.now() - self.created_at > timedelta(days=2)
