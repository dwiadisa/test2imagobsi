from flask import Flask, request, jsonify
from collections import defaultdict

app = Flask(__name__)

def reformat_array(data):
    """
    Reformats a one-dimensional array of dictionaries into a three-level nested structure.
    
    Args:
        data: List of dictionaries with keys: id, name, category, sub_category
    
    Returns:
        Dictionary with three-level nested structure
    """
    result = defaultdict(lambda: defaultdict(list))
    
    for item in data:
        # Extract the required fields
        category = item.get('category')
        sub_category = item.get('sub_category')
        
        # Create simplified item without category and sub_category
        simplified_item = {
            'id': item.get('id'),
            'name': item.get('name')
        }
        
        # Add to the nested structure
        result[category][sub_category].append(simplified_item)
    
    # Convert defaultdict to regular dict for JSON serialization
    return {cat: dict(sub_cats) for cat, sub_cats in result.items()}

@app.route('/reformat', methods=['POST'])
def reformat_endpoint():
    """
    Endpoint that accepts POST requests with JSON data and reformats it.
    """
    try:
        # Get JSON data from request
        data = request.get_json()
        
        if not data or not isinstance(data, list):
            return jsonify({'error': 'Input must be a non-empty array'}), 400
        
        # Validate required fields in each item
        required_fields = ['id', 'name', 'category', 'sub_category']
        for item in data:
            if not all(field in item for field in required_fields):
                return jsonify({'error': f'Each item must contain fields: {required_fields}'}), 400
        
        # Reformate the data
        result = reformat_array(data)
        
        return jsonify(result)
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# Test function for local testing
def test_reformat():
    """Test function to verify the reformatting works correctly"""
    test_data = [
        {"id": 1, "name": "Alice", "category": "A", "sub_category": "X"},
        {"id": 2, "name": "Bob", "category": "B", "sub_category": "Y"},
        {"id": 3, "name": "Charlie", "category": "C", "sub_category": "Z"},
        {"id": 4, "name": "David", "category": "B", "sub_category": "X"}
    ]
    
    result = reformat_array(test_data)
    print("Test Result:")
    print(result)

if __name__ == '__main__':
    # Run the test
    test_reformat()
    
    # Start the Flask server
    app.run(debug=True)