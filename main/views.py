from django.shortcuts import render, redirect
from .forms import RegistrationForm
from django.db.models import Q
from django.http import JsonResponse
from .models import Category, Goods
from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator



def index(request,page=1):
    query = request.GET.get('query', '')
    category_slug = request.GET.get('category', '')  # Получаем slug категории

    categories = Category.objects.all()

    if category_slug:
        # Фильтруем товары по выбранной категории
        category = get_object_or_404(Category, slug=category_slug)
        goods = Goods.objects.filter(category=category)
    elif query:
        goods = Goods.objects.filter(Q(name__icontains=query) | Q(description__icontains=query))
    else:
        goods = Goods.objects.all()

    goods_list = [{'name': good.name, 'path': good.slug} for good in goods]
    cat_list = [{'name': c.name, 'slug': c.slug} for c in categories]

    paginator=Paginator(goods,3)
    current_page=paginator.page(page)


    return render(request, 'main/index.html', {
        'categories': categories,
        'goods': current_page,
        'query': query,
        'goods_list': goods_list,
        'cat_list': cat_list,
        'selected_category': category_slug  # Передаем выбранную категорию в шаблон
    })

def product(request, product_slug):
    product = get_object_or_404(Goods, slug=product_slug)
    context = {
        'product': product
    }
    return render(request, 'main/product.html', context=context)




def registration(request):
   return render(request,'main/registration.html')

def SignIn(request):
   return render(request,'main/SignIn.html')

def basket(request):
   return render(request,'main/basket.html')
