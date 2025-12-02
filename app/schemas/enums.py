from enum import Enum


class Unit(str, Enum):
    """Единицы измерения продуктов"""

    PIECES = "штуки"
    GRAMS = "граммы"
    KILOGRAMS = "килограммы"
    MILLILITERS = "миллилитры"
    LITERS = "литры"


class Category(str, Enum):
    """Основные категории продуктов"""

    DAIRY = "Молочные"
    MEAT = "Мясо"
    FISH = "Рыба"
    VEGETABLES = "Овощи"
    FRUITS = "Фрукты"
    BEVERAGES = "Напитки"
    GROCERY = "Бакалея"
    READY_MEALS = "Готовые блюда"
    FROZEN = "Заморозка"
    BAKERY = "Выпечка"
    OTHER = "Другое"


class ProductStatus(str, Enum):
    """Статусы продукта"""

    FRESH = "fresh"  # свежий
    OPENED = "opened"  # открытый
    EXPIRING_SOON = "expiring_soon"  # скоро испортится
    EXPIRED = "expired"  # просрочен
    FINISHED = "finished"  # закончился