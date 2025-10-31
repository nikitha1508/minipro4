import yaml

def generate_tests():
    with open("test_specs/calc_tests.yaml") as f:
        data = yaml.safe_load(f)
    
    if not data or "tests" not in data:
        print("No tests found in YAML!")
        return

    for test in data["tests"]:
        print("Test:", test)

if __name__ == "__main__":
    generate_tests()
