from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
from django.utils import timezone

class UserManager(BaseUserManager):
    def create_user(self, student_id, phone, password=None, **extra_fields):
        if not student_id and not phone:
            raise ValueError('必须提供学号或手机号')
        user = self.model(student_id=student_id, phone=phone, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, student_id, phone, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        return self.create_user(student_id, phone, password, **extra_fields)

class User(AbstractBaseUser, PermissionsMixin):
    student_id = models.CharField(max_length=20, unique=True, blank=True, null=True, verbose_name='学号')
    phone = models.CharField(max_length=11, unique=True, blank=True, null=True, verbose_name='手机号')
    nickname = models.CharField(max_length=50, blank=True, verbose_name='昵称')
    wechat = models.CharField(max_length=50, blank=True, verbose_name='微信号')
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True, verbose_name='头像')
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    date_joined = models.DateTimeField(default=timezone.now)

    objects = UserManager()

    USERNAME_FIELD = 'student_id'
    REQUIRED_FIELDS = ['phone']

    def __str__(self):
        return self.nickname or self.student_id or self.phone
