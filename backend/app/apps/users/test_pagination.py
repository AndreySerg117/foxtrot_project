import pytest
from django.urls import reverse
from apps.users.models import Shop


@pytest.mark.django_db
def test_pagination_first_page(client):

    for shop in range(7):
        Shop.objects.create(title="shop", poster="", description="qwerty123", opening_hours="")
    response = client.get(reverse("index"))

    page_obj = response.context["page_obj"]

    quantity_shops = len(page_obj.object_list)
    page_number = page_obj.number
    total_number_of_pages = page_obj.paginator.num_pages

    assert response.status_code == 200
    assert quantity_shops == 6
    assert page_number == 1
    assert total_number_of_pages == 2


@pytest.mark.django_db
def test_pagination_second_page(client):

    for shop in range(7):
        Shop.objects.create(title="shop", poster="", description="qwerty123", opening_hours="")
    response = client.get(reverse("index") + "?page=2")

    page_obj = response.context["page_obj"]

    page_number = page_obj.number
    quantity_shops = len(page_obj.object_list)

    assert page_number == 2
    assert quantity_shops == 1
