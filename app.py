from fastapi import FastAPI
from src.users import router
from src.web import pages

app = FastAPI(title='API completa fim-a-fim')

app.include_router(router.router)
app.include_router(pages.router)