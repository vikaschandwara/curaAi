# from fastapi import Request
# from fastapi.responses import JSONResponse
# from logger import logger


# async def catch_exception_middleware(request:Request,call_next):
#     try:
#         return await call_next(request)
#     except Exception as exc:
#         logger.exception("UNHANDLED EXCEPTION")
#         return JSONResponse(status_code=500,content={"error":str(exc)})


























"""
=========================================================
            Global Exception Handling Middleware
=========================================================

This middleware catches any unhandled exception raised
during request processing.

Responsibilities
----------------
1. Prevent application crashes due to unexpected errors.
2. Log the complete exception traceback.
3. Return a standardized JSON error response.

Why use middleware?
-------------------
Instead of wrapping every API endpoint inside individual
try-except blocks, a global middleware provides a single
place to handle unexpected exceptions consistently.

NOTE:
This middleware is intended only for *unhandled* exceptions.
Expected errors (such as validation failures or HTTPExceptions)
should still be handled explicitly within the respective routes.
"""

from fastapi import Request
from fastapi.responses import JSONResponse

from logger import logger


async def catch_exception_middleware(request: Request, call_next):
    """
    Global exception handling middleware.

    Parameters
    ----------
    request : Request
        Incoming FastAPI request.

    call_next : Callable
        Executes the next middleware or API route.

    Returns
    -------
    Response
        Either the normal response returned by the application
        or a standardized JSON error response if an unexpected
        exception occurs.
    """

    try:
        # Pass the request to the next middleware / endpoint.
        return await call_next(request)

    except Exception as exc:
        # ------------------------------------------------------
        # Log the complete exception traceback.
        #
        # logger.exception() automatically includes the stack
        # trace, making debugging significantly easier than
        # using logger.error().
        # ------------------------------------------------------
        logger.exception(
            "Unhandled exception while processing request."
        )

        # Return a consistent JSON error response.
        return JSONResponse(
            status_code=500,
            content={
                "error": str(exc)
            }
        )