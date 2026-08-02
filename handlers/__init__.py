from .start import router as start_router
from .profile import router as profile_router
from .suppliers import router as suppliers_router
from .add_supplier import router as add_supplier_router
from .dictionaries import router as dictionaries_router
from .callbacks import router as callbacks_router

routers = (
    start_router,
    profile_router,
    suppliers_router,
    add_supplier_router,
    dictionaries_router,
    callbacks_router,
)