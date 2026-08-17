def test_delete_user(playwright):
    request = playwright.request.new_context()

    response = request.delete(
        "https://jsonplaceholder.typicode.com/users/1"
    )

    print("Status code:", response.status)

    assert response.status == 200

    request.dispose()