from django.shortcuts import render
def smiley_view(request):
    return render(request,'myapp/angryface.html')

# Create your views here.
