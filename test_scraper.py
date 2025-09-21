import pytest
from scraper import parse_product_data

# Mock HTML content for a successful test
MOCK_HTML_SUCCESS = """
<html>
<body>
    <div class="product-title">Test Product Name</div>
    <div class="product-price">$99.99</div>
    <div class="product-description">This is a test description.</div>
    <div class="product-images">
        <img src="https://example.com/image1.jpg">
        <img src="https://example.com/image2.jpg">
    </div>
</body>
</html>
"""

# Mock HTML for a test with missing elements
MOCK_HTML_MISSING_PRICE = """
<html>
<body>
    <div class="product-title">Product with No Price</div>
    <div class="product-description">A great product, but the price is missing.</div>
</body>
</html>
"""

def test_parse_product_data_success():
    """Test that the function correctly parses all data from valid HTML."""
    data = parse_product_data(MOCK_HTML_SUCCESS)
    assert data is not None
    assert data['name'] == "Test Product Name"
    assert data['price'] == 99.99
    assert data['description'] == "This is a test description."
    assert data['images'] == ['https://example.com/image1.jpg', 'https://example.com/image2.jpg']

def test_parse_product_data_missing_elements():
    """Test how the function handles missing elements gracefully."""
    data = parse_product_data(MOCK_HTML_MISSING_PRICE)
    assert data is not None
    assert data['name'] == "Product with No Price"
    assert data['price'] is None
    assert data['description'] == "A great product, but the price is missing."
    assert 'images' in data

def test_parse_product_data_empty_input():
    """Test the function with empty or invalid input."""
    data = parse_product_data("")
    assert data is None