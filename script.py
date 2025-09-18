import zipfile
import os
import json

# Create the main project structure
project_name = "lic-agent-templates"
base_dir = project_name

# Create all necessary directories
directories = [
    f"{base_dir}/public",
    f"{base_dir}/src/components",
    f"{base_dir}/src/templates",
    f"{base_dir}/src/utils",
    f"{base_dir}/src/hooks",
    f"{base_dir}/templates",
    f"{base_dir}/samples",
    f"{base_dir}/.github/workflows"
]

for directory in directories:
    os.makedirs(directory, exist_ok=True)

print("Created project structure:")
for directory in directories:
    print(f"✓ {directory}")