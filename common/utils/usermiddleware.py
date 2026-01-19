from django.apps import apps
from django.utils.deprecation import MiddlewareMixin


class UserMiddleware(MiddlewareMixin):
    
    def __init__(self, get_response):
        self.get_response = get_response
        super().__init__(get_response)
    
    def __call__(self, request):
        if request.user.is_authenticated:
            try:
                # Get CRM app config
                crm_app = apps.get_app_config('crm')
                
                # Check if import_emails method exists before calling
                if hasattr(crm_app, 'import_emails'):
                    crm_app.import_emails(request.user)
            except Exception as e:
                # Log error but don't break the application
                import logging
                logger = logging.getLogger(__name__)
                logger.debug(f"Could not import emails: {e}")
        
        response = self.get_response(request)
        return response