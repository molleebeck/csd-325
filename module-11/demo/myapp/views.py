# Name: Mollee Beck
# Course: CSD-325 Advanced Python
# Assignment: Module 11 - Django Basics
# Date: December 13, 2026
# Description: Displays a personalized greeting using Django.

from django.http import HttpResponse


def home(request):
    return HttpResponse("Beck says Hello!")