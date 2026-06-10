from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates


app = FastAPI(title="Simple Jinja2 FastAPI App")

BASE_DIR = Path(__file__).resolve().parent

app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")

templates = Jinja2Templates(directory=BASE_DIR / "templates")


BOOKS = [
    {"id": 1, "title": "Atomic Habits", "author": "James Clear"},
    {"id": 2, "title": "Deep Work", "author": "Cal Newport"},
    {"id": 3, "title": "The Pragmatic Programmer", "author": "Andrew Hunt"},
    {"id": 4, "title": "The Art of Computer Programming", "author": "Donald Knuth"},
    {"id": 5, "title": "The C Programming Language", "author": "Brian Kernighan"},
    {"id": 6, "title": "The C++ Programming Language", "author": "Bjarne Stroustrup"},
    {"id": 7, "title": "The Java Programming Language", "author": "James Gosling"},
    {"id": 8, "title": "The Python Programming Language", "author": "Guido van Rossum"},
    {"id": 9, "title": "The Ruby Programming Language", "author": "Yukihiro Matsumoto"},
    {"id": 10, "title": "The Perl Programming Language", "author": "Larry Wall"},
    {"id": 11, "title": "The PHP Programming Language", "author": "Rasmus Lerdorf"},
    {"id": 12, "title": "The Ruby on Rails Framework", "author": "David Heinemeier Hansson"},
    {"id": 13, "title": "The Django Framework", "author": "Adrian Holovaty"},
    {"id": 14, "title": "The Flask Framework", "author": "Armin Ronacher"},
    {"id": 15, "title": "The Symfony Framework", "author": "Fabien Potencier"},
    {"id": 16, "title": "The Laravel Framework", "author": "Taylor Otwell"},
    {"id": 17, "title": "The CodeIgniter Framework", "author": "EllisLab"},
    {"id": 18, "title": "The Yii Framework", "author": "Alexander Makarov"},
    {"id": 19, "title": "The Zend Framework", "author": "Zend Technologies"},
    {"id": 20, "title": "The CakePHP Framework", "author": "Cake Software Foundation"},
    {"id": 21, "title": "The Symphony Framework", "author": "Fabien Potencier"},
    {"id": 22, "title": "The Laravel Framework", "author": "Taylor Otwell"},
    {"id": 23, "title": "The CodeIgniter Framework", "author": "EllisLab"},
    {"id": 24, "title": "The Yii Framework", "author": "Alexander Makarov"},
]


TOP_SELLING_BOOKS = [
    {"id": 1, "title": "Atomic Habits", "author": "James Clear", "sales": "10M+"},
    {"id": 2, "title": "Rich Dad Poor Dad", "author": "Robert Kiyosaki", "sales": "32M+"},
    {"id": 3, "title": "The Psychology of Money", "author": "Morgan Housel", "sales": "6M+"},
    {"id": 4, "title": "Ikigai", "author": "Hector Garcia", "sales": "5M+"},
    {"id": 5, "title": "Deep Work", "author": "Cal Newport", "sales": "2M+"},
]



@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse(
        request,
        "index.html",
        {
            "page_title": "Home",
            "message": "Welcome to a simple FastAPI app using Jinja2.",
            "books": BOOKS,
        },
    )

@app.get("/books")
def get_books():
    return BOOKS

@app.get("/about", response_class=HTMLResponse)
def about(request: Request):
    return templates.TemplateResponse(
        request,
        "about.html",
        {
            "page_title": "About",
            "app_name": "simple Fastapi app using jinja2."
        }
    )

@app.get("/topsellingbooks", response_class=HTMLResponse)
def top_selling_books(request: Request):
    return templates.TemplateResponse(
        request,
        "topselling.html",
        {
            "page_title": "Top Selling Books",
            "top_books": TOP_SELLING_BOOKS
        }
    )