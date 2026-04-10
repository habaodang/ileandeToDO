from django.shortcuts import render

# Create your views here.
def index(request):
    return render(request,'todo/home.html')

def board_page(request):
    return render(request,'todo/board_page.html')