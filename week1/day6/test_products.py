def test_create_product(client):
    response = client.post("/products", json={"name": "Laptop", "price": "999.99"})
    assert response.status_code == 201
    body = response.json()
    assert body["name"] == "Laptop"
    assert body["price"] == "999.99"
    assert body["id"] == 1

# assert body["id"] == 1 relies on every test starting with an empty database.

def create(client, name="Laptop", price="999.99"):
    return client.post("/products", json={"name": name, "price": price})
# create is a helper that sends a POST with default values, so each test needs less setup. Its name
# doesn't start with test_, so pytest doesn't run it as a test.
# client is the test client your fixture provides, and create is a normal function that receives it.

def test_list_products_empty(client):
    response = client.get("/products")
    assert response.status_code == 200
    assert response.json() == []
# test_list_products_empty proves the fixture starts with an empty table.
# .json() turns the response body into a Python dict or list.

def test_get_product_by_id(client):
    created = create(client).json()
    response = client.get(f"/products/{created['id']}")
    assert response.status_code == 200
    assert response.json() == created
# test_get_product_by_id compares the full GET response with the POST response,
# so one assert covers all fields.

def test_get_missing_product_returns_404(client):
    response = client.get("/products/999")
    assert response.status_code == 404
    assert response.json() == {"detail": "Product not found"}
# In the 404 test, == on a dict compares keys and values. This also locks in the lowercase detail key.

def test_duplicate_name_ignoring_case_returns_409(client):
    create(client, name="Laptop")
    response = create(client, name="LAPTOP")
    assert response.status_code == 409
# The 409 test builds its tables from your models, so the NOCASE rule applies here too.
# The 409 test proves the case-insensitive rule because the test database is built from the same
# Product model with create_all, so it gets the same NOCASE collation. If you removed
# collation="NOCASE" from the model, LAPTOP would be accepted with 201 and that test would fail.

def test_delete_product(client):
    created = create(client).json()
    response = client.delete(f"/products/{created['id']}")
    assert response.status_code == 204
    assert client.get(f"/products/{created['id']}").status_code == 404
# test_delete_product checks the status and then confirms with a GET that the product is really gone.

def test_delete_missing_product_returns_404(client):
    assert client.delete("/products/999").status_code == 404
# test_delete_missing_product_returns_404 fits in one line because the status code is all it checks.

def test_patch_price_keeps_name(client):
    created = create(client).json()
    response = client.patch(f"/products/{created['id']}", json={"price": "5.55"})
    assert response.status_code == 200
    assert response.json()["price"] == "5.55"
    assert response.json()["name"] == "Laptop"
# The patch-price test sends only price, then checks both the new price and the unchanged name.

def test_patch_duplicate_name_returns_409(client):
    create(client, name="Laptop")
    other = create(client, name="Mouse", price="19.49").json()
    response = client.patch(f"/products/{other['id']}", json={"name": "laptop"})
    assert response.status_code == 409
# The 409 test creates two products and renames Mouse to laptop, which clashes
# only because of the case-insensitive rule.


def test_patch_null_name_returns_422(client):
    created = create(client).json()
    response = client.patch(f"/products/{created['id']}", json={"name": None})
    assert response.status_code == 422
# # json={"name": None} is sent as a JSON null, which your validator rejects.

def test_create_with_invalid_price_returns_422(client):
    response = create(client, price="0")
    assert response.status_code == 422
# "0" fails the gt=0 rule, so the response is 422.