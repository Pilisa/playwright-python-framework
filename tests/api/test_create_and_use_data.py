def test_create_and_use_data(api_request):

    response = api_request.post(
        "https://jsonplaceholder.typicode.com/posts",
        data={
            "title": "Week 5 Test Data",
            "body": "Created using the API",
            "userId": 1
        }
    )

    print("Status code:", response.status)

    data = response.json()

    print("Created data:", data)

    assert response.status == 201

    assert data["title"] == "Week 5 Test Data"
    assert data["body"] == "Created using the API"
    assert data["userId"] == 1