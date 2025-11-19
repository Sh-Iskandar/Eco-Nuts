from django.db import models
from django.contrib.auth.models import User


class Registration(models.Model):
    name=models.CharField('Имя', max_length=50)
    password=models.CharField('Пароль', max_length=20)
    repeat_password=models.CharField('Пароль еще раз', max_length=15)
    email=models.EmailField('Адрес электронной почты:')
    
    def __str__(self) -> str:
        return super().__str__()
    
    class Meta:
        verbose_name='Регистрация'


class Category(models.Model):
    name=models.CharField(max_length=50,unique=True,verbose_name="Название")
    slug=models.SlugField(max_length=200,unique=True,blank=True,null=True,verbose_name="URL")
    
    def __str__(self) -> str:
        return super().__str__()
    
    class Meta: 
        verbose_name='Категорию'
        verbose_name_plural='Категории'

    def __str__(self) -> str:
        return self.name


class  Goods(models.Model):
    name=models.CharField(max_length=50,unique=True,verbose_name="Название")
    slug=models.SlugField(max_length=200,unique=True,blank=True,null=True,verbose_name="URL")
    description=models.TextField(blank=True,null=True,verbose_name="Описание")
    image=models.ImageField(upload_to='goods_images',blank=True,null=True,verbose_name="Изображение")
    price = models.DecimalField(default=0.00, max_digits=7, decimal_places=2,verbose_name="Цена")
    discount= models.DecimalField(default=0.00, max_digits=4, decimal_places=2,verbose_name="Скидка в %")
    quantity=models.PositiveIntegerField(default=0,verbose_name="Количество")
    category=models.ForeignKey(to=Category,on_delete=models.CASCADE,verbose_name="Категория")

    
    class Meta:
        verbose_name='Товар'
        verbose_name_plural='Товары'

    def __str__(self) -> str:
        return f'{self.name} Количество-{self.quantity}'
    
    def sell_price(self):
        if self.discount:
            return round(self.price-self.price*self.discount/100, 2)
        
        return self.price
    
    def display_id(self):
        return f"{self.id:05}"