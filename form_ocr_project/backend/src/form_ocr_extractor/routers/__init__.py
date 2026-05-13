from .maintainance.healthy import health_router
from .unfilled_form import unfilled_form_router
from .unfilled_form_bff import unfilled_form_bff_router

routers = [
    unfilled_form_router,
    unfilled_form_bff_router,
    health_router,
]
