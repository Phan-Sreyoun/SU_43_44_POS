from django.core.paginator import Paginator
from django.shortcuts import render, redirect
from django.contrib import messages
from unicodedata import category

from my_app.models import Category


def index(request):
    if request.method == "POST":
        category = Category()
        category.category = request.POST['search_item']
        categories = Category.objects.filter(category__icontains =category.category)
        paginator = Paginator(categories, 10)
        page_number = request.GET.get('page')
        page_obj = paginator.get_page(page_number)
        data = {"categories": page_obj}
    else:
        categories = Category.objects.all()
        paginator = Paginator(categories, 10)
        page_number = request.GET.get('page')
        page_obj = paginator.get_page(page_number)
        data = {"categories":page_obj}
    return render(request,"pages/categories/index.html",data)

def show(request):
    return render(request,"pages/categories/create.html")

def create(request):
    category = Category()
    category.category = request.POST['category_name']
    category.full_clean()
    category.save()
    if(category.pk):
        messages.success(request, "Category created successfully")
    return redirect("/category/show")

def delete(request, id):
    category = Category.objects.get(pk=id)
    category.delete()
    messages.success(request, "Category deleted successfully")
    return redirect("/category/index")

def edit(request, id):
    category = Category.objects.get(pk=id)
    data = {"category":category}
    return render(request, "pages/categories/edit.html")

def update(request, id):
    category_existing = Category.objects.get(pk=id)
    category_existing.category = request.POST['category_name']
    category_existing.full_clean()
    category_existing.save()
    messages.success(request, "Category Updated successfully")
    return redirect("/category/edit/{id}")