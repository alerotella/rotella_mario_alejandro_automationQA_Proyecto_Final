import pytest

@pytest.fixture
def posts_data():
    return {
        "title": "Mi primer posteo",
        "body": "contendio referente a mi primer posteo",
        "userId": 1
    }

@pytest.fixture
def users_data():
    return{
        "name": "ale rotella",
        "username":"arot",
        "email": "arot@arot.com"
    }

def pytest_html_report_title(report):
    report.title = "API JSONPLACEHOLDER - POST"
