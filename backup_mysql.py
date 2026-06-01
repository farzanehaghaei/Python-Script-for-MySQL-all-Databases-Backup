#!/usr/bin/env python3

import os
import datetime
import subprocess
import glob

# ——— CONFIGURATION ———
MYSQL_USER = "backup_user"
MYSQL_PASS = "YOUR_PASSWORD"
MYSQL_HOST = "localhost"
BACKUP_DIR = "/mnt/nfs/mysql_backups"   # NFS mounted directory
RETENTION_DAYS = 7                     # delete backups older than X days
# ————————————

# Create backup directory if missing
today = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
target_dir = os.path.join(BACKUP_DIR, today)
os.makedirs(target_dir, exist_ok=True)

# Build mysqldump command (all databases)
dump_file = os.path.join(target_dir, f"all_databases_{today}.sql.gz")
cmd = [
    "mysqldump",
    "--host=" + MYSQL_HOST,
    "--user=" + MYSQL_USER,
    f"--password={MYSQL_PASS}",
    "--all-databases",
]
print(f"Running backup to {dump_file} …")
with open(dump_file, "wb") as f_out:
    p1 = subprocess.Popen(cmd, stdout=subprocess.PIPE)
    p2 = subprocess.Popen(["gzip"], stdin=p1.stdout, stdout=f_out)
    p2.communicate()

print("Backup complete!")

# ——— RETENTION CLEANUP ———
# Remove backups older than X days
threshold = datetime.datetime.now() - datetime.timedelta(days=RETENTION_DAYS)
for d in glob.glob(os.path.join(BACKUP_DIR, "*")):
    dt_str = os.path.basename(d)
    try:
        dt = datetime.datetime.strptime(dt_str, "%Y%m%d-%H%M%S")
        if dt < threshold:
            print(f"Removing old backup: {d}")
            os.system(f"rm -rf {d}")
    except Exception:
        pass
print("Cleanup finished.")
