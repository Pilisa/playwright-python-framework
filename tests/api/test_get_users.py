def test_get_users(playwright):
    request = playwright.request.new_context()

    response = request.get(
        "https://reqres.in/agent/v1/users?limit=2"
    )

    assert response.status == 200

    print(response.json())

    request.dispose()