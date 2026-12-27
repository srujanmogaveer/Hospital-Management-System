import os
import urllib.parse
from pathlib import Path

env_file = Path('.env')
lines = env_file.read_text().splitlines()
new_lines = []
for line in lines:
    if line.startswith('DATABASE_URL='):
        url = line[len('DATABASE_URL='):].strip('"\'')
        if url.startswith("postgresql://"):
            try:
                # url = postgresql://postgres:PASSWORD@host/db
                prefix, remainder = url.split("://", 1)
                creds, host_path = remainder.split("@", 1)
                user, password = creds.split(":", 1)
                
                # unquote first in case they partially quoted
                raw_password = urllib.parse.unquote(password)
                safe_password = urllib.parse.quote(raw_password)
                
                new_url = f"{prefix}://{user}:{safe_password}@{host_path}"
                new_lines.append(f"DATABASE_URL={new_url}")
            except Exception as e:
                new_lines.append(line)
        else:
            new_lines.append(line)
    else:
        new_lines.append(line)

env_file.write_text('\n'.join(new_lines) + '\n')
print("Fixed .env file.")
