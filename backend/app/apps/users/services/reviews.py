from apps.users.models import Review


def create_review(*, shop, user, rating, comment):
    return Review.objects.get_or_create(
        shop=shop,
        user=user,
        defaults={
            "rating": rating,
            "comment": comment,
        },
    )
