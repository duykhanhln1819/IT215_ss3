from fastapi import FastAPI

app = FastAPI()

books = [
    {
        "id" : 1,
        "tilte": "python co ban",
        "author" : "Le minh thu",
        "category": "programming",
        "year" : "2022"
    },
    {
        "id": 2,
        "title": "Web API Design",
        "author": "Phạm Lan Hồng",
        "category": "web",
        "year": 2021
    },
    {
        "id": 3,
        "title": "Database System",
        "author": "Lê Minh Huyền",
        "category": "database",
        "year": 2020
    },
    {
        "id": 4,
        "title": "Clean Code",
        "author": "Lê Ánh Linh",
        "category": "programming",
        "year": 2008
    },
    {
        "id": 5,
        "title": "Computer Network",
        "author": "Vũ Hồng Vân",
        "category": "network",
        "year": 2019
    }
]

@app.get("/health")
def health():
    return{
        "message" : "liberry"
    }
@app.get("/book")
def get_book():
    return books