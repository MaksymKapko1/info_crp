import asyncio
import logging

from fastapi import APIRouter, HTTPException
from starlette import status
from starlette.responses import Response

from app.models.wallet_model import GenerateRequest
from app.utils.generate_wallets import generate_wallet

logger = logging.getLogger(__name__)

router = APIRouter(
    prefix="/wallets",
    tags=["Wallets"],
)

@router.post("/create_wallet")
async def create_wallet_csv(params: GenerateRequest):
    try:
        csv_content = await asyncio.to_thread(generate_wallet, params)
    except Exception:
        logger.exception(f"Ошибка при генерации кошельков")
        raise HTTPException(status.HTTP_500_INTERNAL_SERVER_ERROR)

    return Response(
        content=csv_content,
        media_type="text/csv",
        headers={
            "Content-Disposition": f'attachment; filename="wallets_{params.count}.csv"',
            "Cache-Control": "no-store",
        },

    )

