from .models import CompanyProfile


def company_profile(request):
    if request.user.is_authenticated:
        return {
            'company_profile': CompanyProfile.objects.filter(user=request.user).first()
        }
    return {'company_profile': None}