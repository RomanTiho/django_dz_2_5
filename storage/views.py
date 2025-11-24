from django.shortcuts import render
from django.http import HttpResponse
from .models import Product
from django.utils import timezone
from datetime import timedelta
import random
from decimal import Decimal

NAMES = [
    "Молоко", "Сир Гауда", "Ковбаса варена", "Йогурт натуральний", "Масло вершкове",
    "Куряче філе", "Яблука", "Банани", "Хліб пшеничний", "Шоколад молочний",
    "Печиво вівсяне", "Сметана 20%", "Картопля", "Морква", "Томати", "Огірки"
]

CATEGORIES = [
    "Молочні продукти", "М'ясо та ковбаси", "Овочі", "Фрукти", "Хлібобулочні вироби",
    "Солодощі", "Напої"
]

BRANDS_ADDITIVES = ["", " «Домашнє»", " органічне", " преміум", " від фермера", " дитяче"]


def products_list(request):
    products = Product.objects.all().order_by('id')
    html = """
    <h1>Продукти харчування на складі</h1>
    <table border="1" cellpadding="10" cellspacing="0" style="border-collapse: collapse;">
        <tr style="background: #e0e0e0;">
            <th>ID</th>
            <th>Назва</th>
            <th>Категорія</th>
            <th>Вага (г)</th>
            <th>Термін придатності</th>
            <th>Ціна (грн)</th>
        </tr>
    """
    for p in products:
        html += f"""
        <tr>
            <td>{p.id}</td>
            <td>{p.name}</td>
            <td>{p.category}</td>
            <td>{p.weight_grams}</td>
            <td>{p.expiry_date}</td>
            <td>{p.price}</td>
        </tr>
        """
    html += f"</table><p><strong>Всього: {products.count()} товарів</strong></p>"
    html += '<hr><p><a href="/">← На головну</a></p>'
    return HttpResponse(html)


def replenish(request, count):
    if not (1 <= count <= 100):
        return HttpResponse("Помилка: кількість має бути від 1 до 100", status=400)

    created = 0
    for _ in range(count):
        name = random.choice(NAMES) + random.choice(BRANDS_ADDITIVES)
        Product.objects.create(
            name=name,
            category=random.choice(CATEGORIES),
            weight_grams=random.randint(50, 5000),
            expiry_date=timezone.now().date() + timedelta(days=random.randint(1, 365)),
            price=Decimal(round(random.uniform(15.0, 799.99), 2))
        )
        created += 1

    return HttpResponse(f"""
    <h2>Успішно додано {created} нових продуктів!</h2>
    <p><a href="/products">→ Переглянути всі товари</a></p>
    <p><a href="/">← На головну</a></p>
    """)