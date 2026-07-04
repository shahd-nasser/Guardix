from .models import UserProfile


def user_role(request):

    role = None

    if request.user.is_authenticated:

        try:
            profile = UserProfile.objects.get(
                user=request.user
            )

            role = profile.role

        except UserProfile.DoesNotExist:
            pass

    return {
        'user_role': role
    }