import pytest
from django.urls import reverse

from apps.users.models import Review


@pytest.mark.django_db
def test_like_toggle_post_adds_like(client, regular_user, regular_liking_user, regular_shop):
    review = Review.objects.create(
        shop=regular_shop,
        user=regular_user,
        rating=5,
        comment="Good shop",
    )

    client.force_login(regular_liking_user)
    url = reverse("review_like_toggle", args=[review.pk])
    response = client.post(url)

    assert response.status_code == 302
    assert review.likes.count() == 1


@pytest.mark.django_db
def test_like_toggle_second_post_removes_like(client, regular_user, regular_liking_user, regular_shop):
    review = Review.objects.create(
        shop=regular_shop,
        user=regular_user,
        rating=5,
        comment="Good shop",
    )

    client.force_login(regular_liking_user)
    url = reverse("review_like_toggle", args=[review.pk])
    client.post(url)
    response = client.post(url)

    assert response.status_code == 302
    assert review.likes.count() == 0


@pytest.mark.django_db
def test_like_toggle_get_returns_405(client, regular_user, regular_liking_user, regular_shop):
    review = Review.objects.create(
        shop=regular_shop,
        user=regular_user,
        rating=5,
        comment="Good shop",
    )

    client.force_login(regular_liking_user)
    url = reverse("review_like_toggle", args=[review.pk])
    response = client.get(url)

    assert response.status_code == 405
    assert review.likes.count() == 0
