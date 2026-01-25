from django.shortcuts import render
from django.http import HttpResponse
from .models import Question

def index(request):
    lastest_question_list = Question.objects.order_by("-pub_date")[:5]
    output = ", ".join([q.question_text for q in lastest_question_list])
    return HttpResponse(output)


def test(request):
    return HttpResponse("tryng a new page")

def  detail(request,question_id):
    return HttpResponse(f"You are looking at question {question_id}")

def result(request,question_id):
    return HttpResponse(f"You are looking at the result  of question {question_id}")
    

def vote(request,question_id):
    return HttpResponse(f"You are   voting on question {question_id}")