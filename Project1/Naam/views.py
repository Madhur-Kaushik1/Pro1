from django.shortcuts import render
from django.http import HttpResponse
from .models import model_class
from .form import model_class_form
from django.shortcuts import get_object_or_404,redirect,HttpResponseRedirect

# Create your views here.
def nav(request):
    return render(request, 'layout.html')

def listing(request):
    data = model_class.objects.all()
    return render(request, 'listing.html', {'data': data})

def creation(request):
    if request.method == "POST":
        data = model_class_form(request.POST)

        if data.is_valid():
            data.save()
            return redirect('listing')

    else:
        data = model_class_form()
    return render(request, 'creation.html', {'data': data})

def edit(request, id):
    edit_data = get_object_or_404(model_class,pk = id)

    if request.method == "POST":
        data = model_class_form(request.POST, instance = edit_data)
        data.save()
        return redirect('listing')
    
    else:
        data = model_class_form(instance = edit_data)
    return render(request, 'creation.html', {'data': data})

def delete(request, id):
    data = get_object_or_404(model_class, pk = id)

    if request.method == "POST":
        data.delete()
        return redirect('listing')

    else:
        return render(request, 'delete_data.html', {'data': data})