def test_create_post(playwright):
    request = playwright.request.new_context()

    post_data = {
        "title": "Learning API Testing",
        "body": "I am learning Playwright with Python!",
        "userId": 1
    }

    response = request.post(
        "https://jsonplaceholder.typicode.com/posts",
        data=post_data
    )

    assert response.status == 201

    response_data = response.json()

    print(response_data)

    assert response_data["title"] == "Learning API Testing"
    assert response_data["body"] == "I am learning Playwright with Python!"
    assert response_data["userId"] == 1

    request.dispose()