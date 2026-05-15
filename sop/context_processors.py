def custom_admin_text(request):
    if request.user.is_authenticated:
        if request.user.is_superuser:
            return {
                "custom_site_brand": "Ambrane Admin Panel"
            }
        else:
            return {
                "custom_site_brand": "Dashboard"
            }
    return {}