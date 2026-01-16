from fastapi import APIRouter

router = APIRouter()


@router.get("/")
async def root():
    """Return a welcome message for the API.

    Returns:
        dict[str, str]: A dictionary containing the welcome message.
    """
    return {"message": "Welcome to the API"}


@router.get("/health")
async def health():
    """Return the health status of the application.

    Returns:
        dict: A dictionary containing the health status.
    """
    return {"status": "ok"}
