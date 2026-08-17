def test_response_validation(playwright):
    request = playwright.request.new_context()

    response = request.get(
        "https://jsonplaceholder.typicode.com/users/1"
    )

    print("Status code:", response.status)

    data = response.json()

    print("Response data:", data)

    # Check the status code
    assert response.status == 200

    # Check the response data
    assert data["id"] == 1
    assert data["name"] == "Leanne Graham"
    assert data["username"] == "Bret"
    assert data["email"] == "Sincere@april.biz"

    request.dispose()