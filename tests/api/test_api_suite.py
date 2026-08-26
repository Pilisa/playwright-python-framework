def test_get_user_details(api_request):

    response = api_request.get(
        "https://jsonplaceholder.typicode.com/users/1",
        headers={
            "Accept": "application/json"
        }
    )

    print("Status code:", response.status)

    data = response.json()

    print("Response data:", data)

    # Validate status
    assert response.status == 200

    # Validate response data
    assert data["id"] == 1
    assert data["name"] == "Leanne Graham"
    assert data["username"] == "Bret"

    # Validate response header
    content_type = response.headers.get("content-type")

    assert content_type is not None
    assert "application/json" in content_type