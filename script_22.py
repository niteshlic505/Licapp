# Create the ZIP file with all components
import zipfile

def add_directory_to_zip(zip_file, directory_path, base_path=""):
    """Add all files in a directory to the zip file"""
    for root, dirs, files in os.walk(directory_path):
        for file in files:
            file_path = os.path.join(root, file)
            # Create the archive path relative to the base directory
            archive_path = os.path.relpath(file_path, base_path) if base_path else file_path
            zip_file.write(file_path, archive_path)

# Create the ZIP file
zip_filename = f"{project_name}.zip"
with zipfile.ZipFile(zip_filename, 'w', zipfile.ZIP_DEFLATED) as zip_file:
    add_directory_to_zip(zip_file, base_dir, ".")

# Get the size of the ZIP file
zip_size = os.path.getsize(zip_filename)
zip_size_mb = zip_size / (1024 * 1024)

print(f"✅ Created complete LIC Agent Template Generator!")
print(f"📦 ZIP file: {zip_filename}")
print(f"📏 Size: {zip_size_mb:.2f} MB")

# Verify the ZIP contents
print(f"\n📁 Project structure:")
with zipfile.ZipFile(zip_filename, 'r') as zip_file:
    file_list = zip_file.namelist()
    
    # Group files by directory
    directories = {}
    for file_path in file_list:
        if '/' in file_path:
            dir_name = file_path.split('/')[1] if file_path.count('/') > 1 else 'root'
        else:
            dir_name = 'root'
            
        if dir_name not in directories:
            directories[dir_name] = []
        directories[dir_name].append(file_path)
    
    for dir_name, files in sorted(directories.items()):
        print(f"📂 {dir_name}/")
        for file in sorted(files)[:5]:  # Show first 5 files
            print(f"   └── {os.path.basename(file)}")
        if len(files) > 5:
            print(f"   └── ... and {len(files) - 5} more files")

print(f"\n🚀 Ready for deployment!")
print(f"📝 Next steps:")
print(f"   1. Extract {zip_filename}")
print(f"   2. Run: npm ci && npm start")
print(f"   3. For production: npm run build")
print(f"   4. Deploy to Netlify: netlify deploy --prod --dir=build")