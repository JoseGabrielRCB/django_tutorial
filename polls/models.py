import datetime

from django.db import models
from django.utils import timezone

# Create your models here.

class Question(models.Model):
    question_text = models.CharField(max_length=200)
    pub_date = models.DateTimeField("date publishe")
    def __str__(self):
        return self.question_text
    def was_published_recently(self):
        return self.pub_date >= timezone.now() - datetime.timedelta(days=1)

class Choice(models.Model):
    question = models.ForeignKey(Question,on_delete=models.CASCADE)
    choice_text = models.CharField(max_length=200)
    votes =  models.IntegerField(default=0)
    def __str__(self):
        return self.choice_text

class Pet(models.Model):
    name = models.CharField(max_length=50)
    peso = models.FloatField(default=0.0)
    def __str__(self):
        return self.name

class Dono(models.Model):
    animal = models.ForeignKey(Pet,on_delete= models.CASCADE)
    nome= models.CharField(max_length=50)
    idade = models.IntegerField(default=18)
    endereco = models.CharField(max_length=1000)
    def __str__(self):
        return self.nome
