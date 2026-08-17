def test_get_users(api_request):

    response = api_request.get(
        "https://reqres.in/agent/v1/users?limit=2"
    )

    print("Status code:", response.status)
    print("Response:", response.json())

    assert response.status == 200