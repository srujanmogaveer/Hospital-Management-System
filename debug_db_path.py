
import os
import django
import sys

# Force output to file to avoid encoding/truncation issues
with open('debug_db_path_final.txt', 'w') as f:
    try:
        f.write(f"CWD: {os.getcwd()}\n")
        
        os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hospitalmanagement.settings')
        django.setup()
        
        from django.conf import settings
        db_path = settings.DATABASES['default']['NAME']
        f.write(f"RESOLVED DB PATH: {db_path}\n")
        
        # Check if file exists
        if os.path.exists(db_path):
            f.write("DB File EXISTS at this path.\n")
            f.write(f"Size: {os.path.getsize(db_path)} bytes\n")
        else:
            f.write("DB File DOES NOT EXIST at this path.\n")
            
    except Exception as e:
        f.write(f"ERROR: {str(e)}\n")
