from django.db import models
from accounts.models import User


class Benefactor(models.Model):
    CHOICES = [( 0 , 'مبتدی'),
               ( 1 , 'متوسط'),
               ( 2 , 'متخصص'),
    ]
    user = models.OneToOneField(User , on_delete=models.CASCADE)
    experience = models.SmallIntegerField( default= 0 , choices=CHOICES)
    free_time_per_week = models.PositiveSmallIntegerField(default= 0)


class Charity(models.Model):
    user = models.OneToOneField(User , on_delete=models.CASCADE)
    name = models.CharField(max_length= 50)
    reg_number = models.CharField(max_length= 10)


class TaskManager(models.Manager):
    def related_tasks_to_charity(self, user):
        return self.filter(charity__user=user)

    def related_tasks_to_benefactor(self, user):
        return self.filter(assigned_benefactor__user=user)

    def all_related_tasks_to_user(self, user):
        return self.filter(
            models.Q(charity__user=user) | 
            models.Q(assigned_benefactor__user=user) | 
            models.Q(state=self.model.State.PENDING)
        )


class Task(models.Model):
    class Gender(models.TextChoices):
        MALE = 'M' , 'Male'
        FEMALE = 'F' , 'Female'
    
    class State(models.TextChoices):
        PENDING = 'P' , 'Pending'
        WAITING = 'W' , 'Waiting'
        ASSIGNED = 'A' , 'Assigned'
        DONE = 'D' , 'Done'
    assigned_benefactor = models.ForeignKey(Benefactor , null=True , on_delete=models.SET_NULL)
    charity = models.ForeignKey(Charity , on_delete=models.CASCADE)
    age_limit_from = models.IntegerField(null=True, blank=True)
    age_limit_to = models.IntegerField(null=True , blank=True)
    date = models.DateField(null=True , blank=True)
    description = models.TextField(max_length=500 , null=True , blank=True)
    gender_limit = models.CharField(max_length= 1 , choices=Gender.choices , null=True , blank=True)
    state = models.CharField(max_length= 1 , default= State.PENDING , choices= State.choices)
    title = models.CharField(max_length=60)
    objects = TaskManager()