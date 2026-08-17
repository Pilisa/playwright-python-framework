def test_update_user(playwright):
    request = playwright.request.new_context()

    response = request.put(
        "https://jsonplaceholder.typicode.com/users/1",
        data={
            "name": "Pilisa Updated",
            "email": "pilisa@example.com"
        }
    )

    print("Status code:", response.status)
    print("Response:", response.json())

    assert response.status == 200

    request.dispose()