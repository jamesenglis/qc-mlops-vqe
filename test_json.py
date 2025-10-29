import numpy as np
import json

print("🧪 Testing JSON Serialization with NumPy Types")

# Test data with numpy types
test_data = {
    "numpy_int": np.int64(42),
    "numpy_float": np.float64(3.14159),
    "numpy_array": np.array([1, 2, 3]),
    "regular_int": 42,
    "regular_float": 3.14159,
    "regular_list": [1, 2, 3]
}

print("Original data types:")
for key, value in test_data.items():
    print(f"  {key}: {type(value)}")

def convert_numpy_types(obj):
    """Convert numpy types to native Python types for JSON serialization"""
    if isinstance(obj, (np.integer, np.int64, np.int32)):
        return int(obj)
    elif isinstance(obj, (np.floating, np.float64, np.float32)):
        return float(obj)
    elif isinstance(obj, np.ndarray):
        return obj.tolist()
    elif isinstance(obj, dict):
        return {key: convert_numpy_types(value) for key, value in obj.items()}
    elif isinstance(obj, list):
        return [convert_numpy_types(item) for item in obj]
    else:
        return obj

# Convert numpy types
converted_data = convert_numpy_types(test_data)

print("\nConverted data types:")
for key, value in converted_data.items():
    print(f"  {key}: {type(value)}")

# Test JSON serialization
try:
    json_string = json.dumps(converted_data, indent=2)
    print("\n✅ JSON serialization successful!")
    print("Sample JSON:")
    print(json_string)
except Exception as e:
    print(f"❌ JSON serialization failed: {e}")
