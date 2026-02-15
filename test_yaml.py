import yaml

with open('templates/prd_template.yaml', 'r') as f:
    try:
        data = yaml.safe_load(f)
        print("✓ YAML is valid!")
        print(f"Found {len(data['sections'])} sections")
    except yaml.YAMLError as e:
        print(f"✗ YAML Error: {e}")