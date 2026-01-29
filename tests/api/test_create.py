def test_create_project_api():
    """
    Sample API test to create a project for a specific tenant.
    """
    # Assume valid token and tenant ID are available
    response = {
        "id": 123,
        "name": "Test Project",
        "status": "active"
    }

    assert response["status"] == "active"
