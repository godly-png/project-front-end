from django.shortcuts import render,redirect
from django.http import HttpResponse
from .forms import studentform


# Create your views here.
def home(request):
    return render(request,'gigi.html')
def student_view(request):
    if request.method == 'POST':
        form = studentform(request.POST)
        if form.is_valid():
            form.save()
            return redirect('student_view')
        else:
            form=studentform()
            return render(request,'student.html',{'form':form})