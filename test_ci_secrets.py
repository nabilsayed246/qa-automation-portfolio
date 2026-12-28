import os

def test_api_key_is_available():
    api_key = os.getenv("API_KEY")
    assert api_key is not None
    assert api_key != ""
