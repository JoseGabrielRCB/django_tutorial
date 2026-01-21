from django.db import models

# Create your models here.

class Question(models.Model):
    question_text = models.CharField(max_length=200)
    pub_date = models.DateTimeField("date publishe")

class Choice(models.Model):
    question = models.ForeignKey(Question,on_delete=models.CASCADE)
    choice_text = models.CharField(max_length=200)
    votes =  models.IntegerField(default=0)

class Pet(models.Model):
    name = models.CharField(max_length=50)
    peso = models.FloatField(default=0.0)

class Dono(models.Model):
    question = models.ForeignKey(Pet,on_delete= models.CASCADE)
    nome= models.CharField(max_length=50)
    idade = models.IntegerField(default=18)
    endereco = models.CharField(max_length=1000)
