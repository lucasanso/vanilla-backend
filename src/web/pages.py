from fastapi import APIRouter
from fastapi.responses import FileResponse

router = APIRouter(tags=["Renderizadores"])

@router.get('/', name='Teste')
def renderiza_html():
    return FileResponse("src/templates/index.html")
