from apps.users.services.reviews import create_review

from apps.users.models import Review


def test_creating_one_review(regular_shop, regular_user):
    review, created = create_review(shop=regular_shop, user=regular_user, rating=5, comment="Good shop")

    same_review, created_again = create_review(shop=regular_shop, user=regular_user, rating=5, comment="Good shop")

    assert created is True
    assert created_again is False
    assert review.pk == same_review.pk
    assert Review.objects.filter(shop=regular_shop, user=regular_user).count() == 1
