"""
Custom postprocessing hooks for DRF Spectacular schema generation.
This removes duplicate JWT authentication schemes from the OpenAPI schema.
"""

def remove_duplicate_jwt_auth(result, generator, request, public):
    """
    Remove duplicate jwtAuth scheme from the OpenAPI schema.
    Keep only 'Bearer' and 'cookieAuth' for clean API documentation.
    
    Args:
        result: The OpenAPI schema dictionary
        generator: The schema generator instance
        request: The HTTP request object
        public: Boolean indicating if this is a public schema
        
    Returns:
        Modified OpenAPI schema with duplicate auth removed
    """
    
    # Remove jwtAuth from security schemes if it exists
    if 'components' in result and 'securitySchemes' in result['components']:
        security_schemes = result['components']['securitySchemes']
        
        # List of auth schemes to keep
        allowed_schemes = {'Bearer', 'cookieAuth'}
        
        # Remove any schemes not in our allowed list
        schemes_to_remove = [
            scheme for scheme in list(security_schemes.keys())
            if scheme not in allowed_schemes
        ]
        
        for scheme in schemes_to_remove:
            del security_schemes[scheme]
        
        # Ensure Bearer scheme has correct configuration
        if 'Bearer' in security_schemes:
            security_schemes['Bearer'] = {
                'type': 'http',
                'scheme': 'bearer',
                'bearerFormat': 'JWT',
                'description': 'Enter your JWT token obtained from /api/v1/auth/login/'
            }
        
        # Ensure cookieAuth has correct configuration
        if 'cookieAuth' in security_schemes:
            security_schemes['cookieAuth'] = {
                'type': 'apiKey',
                'in': 'cookie',
                'name': 'sessionid',
                'description': 'Session authentication for browsing API in browser'
            }
    
    # Clean up global security requirements
    if 'security' in result:
        cleaned_security = []
        for security_item in result['security']:
            # Only keep Bearer and cookieAuth
            cleaned_item = {
                k: v for k, v in security_item.items() 
                if k in ['Bearer', 'cookieAuth']
            }
            if cleaned_item:
                cleaned_security.append(cleaned_item)
        result['security'] = cleaned_security
    
    # Clean up security in individual path operations
    if 'paths' in result:
        for path, path_item in result['paths'].items():
            for method in ['get', 'post', 'put', 'patch', 'delete', 'options', 'head']:
                if method in path_item and isinstance(path_item[method], dict):
                    operation = path_item[method]
                    if 'security' in operation:
                        cleaned_security = []
                        for security_item in operation['security']:
                            # Only keep Bearer and cookieAuth
                            cleaned_item = {
                                k: v for k, v in security_item.items()
                                if k in ['Bearer', 'cookieAuth']
                            }
                            if cleaned_item:
                                cleaned_security.append(cleaned_item)
                        operation['security'] = cleaned_security
    
    return result