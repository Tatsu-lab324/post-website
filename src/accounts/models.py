from django.db import models
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin, BaseUserManager

class CustomUserManager(BaseUserManager):
    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError("email field is needed")
        
        user:User = self.model(
            email=self.normalize_email(email),
        )

        user.set_password(password)
        user.save(using=self._db)

        return user

    def create_superuser(self, email=None, password=None, **extra_fields):
        if not email:
            raise ValueError("email field is needed")
        
        user:User = self.model(
            email=self.normalize_email(email),
        )

        user.set_password(password)

        user.staff = True
        user.is_superuser = True
        user.save(using=self._db)

        return user

    def create_staffusr(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError("email field is needed")
        
        user:User = self.model(
            email = self.normalize_email(email),
        )

        user.set_password(password)
        user.staff =True

        return user



class User(AbstractBaseUser, PermissionsMixin):
    email = models.EmailField(verbose_name="E-mail", max_length=254, unique=True, blank=False, null=False)
    active = models.BooleanField(default=True)
    staff = models.BooleanField(default=False)

    USERNAME_FIELD = "email"

    objects = CustomUserManager()

    def __str__(self):
        return self.email
    
    @property
    def is_active(self):
        return self.active
    
    @property
    def is_staff(self):
        return self.active
    

