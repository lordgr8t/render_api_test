from fastapi import FastAPI

# Создаем экземпляр приложения FastAPI
app = FastAPI()

# Пример данных (замените на свою БД)
fake_db = {
    1: {"name": "Apple", "price": 100},
    2: {"name": "Banana", "price": 50},
}

# Роут для главной страницы
@app.get("/")
def home():
    return {"message": "Welcome to my API!"}

# Получить все товары
@app.get("/items")
def get_items():
    return fake_db

# Получить товар по ID
@app.get("/items/{item_id}")
def get_item(item_id: int):
    if item_id not in fake_db:
        return {"error": "Item not found"}
    return fake_db[item_id]

# Добавить новый товар (POST-запрос)
@app.post("/items")
def add_item(name: str, price: float):
    new_id = max(fake_db.keys()) + 1
    fake_db[new_id] = {"name": name, "price": price}
    return {"message": "Item added", "id": new_id}
