def test_api_headers(api_request):

    response = api_request.get(
        "https://jsonplaceholder.typicode.com/users/1",
        headers={
            "Accept": "application/json"
        }
    )

    print("Status code:", response.status)
    print("Response headers:", response.headers)

    assert response.status == 200

    content_type = response.headers.get("content-type")

    assert content_type is not None
    assert "application/json" in content_type