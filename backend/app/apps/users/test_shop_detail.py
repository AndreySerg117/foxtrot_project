import pytest
from django.contrib.auth import get_user_model
from django.db import connection
from django.test.utils import CaptureQueriesContext
from django.urls import reverse

from apps.users.models import Shop, Review, ReviewReply, ReviewLike


def create_reviews(shop, count):
    User = get_user_model()
    for i in range(count):
        user = User.objects.create_user(
            username=f"user_{shop.pk}_{i}",
            email=f"user_{shop.pk}_{i}@example.com",
            password="testpass12345",
        )

        review = Review.objects.create(
            shop=shop,
            user=user,
            rating=5,
            comment=f"Review {i}",
        )

        ReviewReply.objects.create(
            reviews=review,
            user=user,
            text=f"Reply {i}",
        )

        ReviewLike.objects.create(
            review=review,
            user=user,
        )


def count_queries(client, shop):
    with CaptureQueriesContext(connection) as ctx:
        response = client.get(reverse("shop_detail", args=[shop.pk]))

    assert response.status_code == 200
    return len(ctx.captured_queries)


@pytest.mark.django_db
def test_shop_detail_query_count(client):
    small_shop = Shop.objects.create(title="Small shop", description="3 reviews")
    big_shop = Shop.objects.create(title="Big shop", description="10 reviews")
    huge_shop = Shop.objects.create(title="Huge shop", description="100 reviews")

    create_reviews(small_shop, 3)
    create_reviews(big_shop, 10)
    create_reviews(huge_shop, 100)

    client.get(reverse("shop_detail", args=[small_shop.pk]))

    small_queries = count_queries(client, small_shop)
    big_queries = count_queries(client, big_shop)
    huge_queries = count_queries(client, huge_shop)

    assert small_queries == big_queries
    assert big_queries == huge_queries
