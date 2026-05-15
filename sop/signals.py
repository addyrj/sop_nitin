from django.db.models.signals import post_delete, post_save
from django.dispatch import receiver
from django.db.models.signals import pre_save, post_delete
from django.db.models.signals import m2m_changed
from .models import MediaFile,MediaBucket
import os,shutil
from django.contrib.auth.models import User
from .models import Admin, ProductionAdmin, VolumeTV, DisplayTV,ProductionLineTV,ProductionLine

_deleted_folders = set()   # 🔥 global tracker

@receiver(post_delete, sender=Admin)
def delete_admin_reference_from_user(sender, instance, **kwargs):
    User.objects.get(id=instance.user_id).delete()
    print("Reference deleted")

@receiver(post_delete, sender=ProductionAdmin)
def delete_productionadmin_reference_from_user(sender, instance, **kwargs):
    User.objects.get(id=instance.user_id).delete()
    print("Reference deleted")
    
    


@receiver(post_save, sender=DisplayTV)
def create_user_for_displaytv_and_setvolumetv(sender, instance, created, **kwargs):
    if created and instance.user is None:
        username = f"display_{instance.display_number}"

        user = User.objects.create_user(
            username=username,
            password=User.objects.make_random_password()
        )

        instance.user = user
        instance.save(update_fields=["user"])

        VolumeTV.objects.create(displaytv=instance, volume_tv=0)

        print("Signal run : User instance for displaytv and VolumeTV have been created!")






@receiver(m2m_changed, sender=ProductionLine.display_tv.through)
def create_production_line_tv(sender, instance, action, pk_set, **kwargs):
    if action == "post_add":
        for tv_id in pk_set:
            ProductionLineTV.objects.get_or_create(
                production_line=instance,
                display_tv_id=tv_id,
                defaults={"status": "pending"}
            )