import re
import sys
import os
from data_models import WhoamiModel, UnameModel, UptimeModel, DfModel, DiskUsageEntry, SystemctlModel
import json

def parse_whoami(folder_path: str) -> dict:
    """Parse whoami command output"""
    file_path = os.path.join(folder_path, "whoami.txt")

    with open(file_path, 'r') as f:
        content = f.read().strip()

    # Extract username (should be a single line)
    username_match = re.search(r'^(.+)$', content, re.MULTILINE)
    username = username_match.group(1).strip() if username_match else ""

    model = WhoamiModel(username=username)
    return model.model_dump()


def parse_uname(folder_path: str) -> dict:
    """Parse uname -a command output"""
    file_path = os.path.join(folder_path, "uname_-a.txt")

    with open(file_path, 'r') as f:
        content = f.read().strip()

    # Pattern: Linux hostname kernel_release kernel_version machine processor hardware_platform OS
    # Example: Linux saketh-T480 6.6.87.2-microsoft-standard-WSL2 #1 SMP PREEMPT_DYNAMIC ... x86_64 x86_64 x86_64 GNU/Linux
    parts = content.split()

    model = UnameModel(
        kernel_name=parts[0] if len(parts) > 0 else "",
        hostname=parts[1] if len(parts) > 1 else "",
        kernel_release=parts[2] if len(parts) > 2 else "",
        kernel_version=" ".join(parts[3:-4]) if len(parts) > 7 else "",
        machine=parts[-4] if len(parts) > 3 else "",
        processor=parts[-3] if len(parts) > 2 else "",
        hardware_platform=parts[-2] if len(parts) > 1 else "",
        operating_system=parts[-1] if len(parts) > 0 else "",
        raw_output=content
    )
    return model.model_dump()


def parse_uptime(folder_path: str) -> dict:
    """Parse uptime command output"""
    file_path = os.path.join(folder_path, "uptime.txt")

    with open(file_path, 'r') as f:
        content = f.read().strip()

    # Pattern: 13:21:12 up  8:41,  2 users,  load average: 0.04, 0.03, 0.01
    time_match = re.search(r'^\s*(\d+:\d+:\d+)', content)
    current_time = time_match.group(1) if time_match else ""

    uptime_match = re.search(r'up\s+(.+?),\s+\d+\s+users?', content)
    uptime_duration = uptime_match.group(1).strip() if uptime_match else ""

    users_match = re.search(r'(\d+)\s+users?', content)
    users_count = int(users_match.group(1)) if users_match else 0

    load_match = re.search(r'load average:\s*([\d.]+),\s*([\d.]+),\s*([\d.]+)', content)
    load_1min = float(load_match.group(1)) if load_match else 0.0
    load_5min = float(load_match.group(2)) if load_match else 0.0
    load_15min = float(load_match.group(3)) if load_match else 0.0

    model = UptimeModel(
        current_time=current_time,
        uptime_duration=uptime_duration,
        users_count=users_count,
        load_average_1min=load_1min,
        load_average_5min=load_5min,
        load_average_15min=load_15min,
        raw_output=content
    )
    return model.model_dump()


def parse_df(folder_path: str) -> dict:
    """Parse df -h command output"""
    file_path = os.path.join(folder_path, "df_-h.txt")

    with open(file_path, 'r') as f:
        content = f.read().strip()

    lines = content.split('\n')
    filesystems = []

    # Skip header line
    for line in lines[1:]:
        if not line.strip():
            continue

        # Pattern: Filesystem Size Used Avail Use% Mounted on
        parts = line.split()
        if len(parts) >= 6:
            entry = DiskUsageEntry(
                filesystem=parts[0],
                size=parts[1],
                used=parts[2],
                available=parts[3],
                use_percent=parts[4],
                mounted_on=" ".join(parts[5:])  # Handle mounted paths with spaces
            )
            filesystems.append(entry)

    model = DfModel(
        filesystems=filesystems,
        total_entries=len(filesystems)
    )
    return model.model_dump()


def parse_systemctl(folder_path: str) -> dict:
    """Parse systemctl is-active command output"""
    file_path = os.path.join(folder_path, "systemctl_is-active_apache2.txt")

    with open(file_path, 'r') as f:
        content = f.read().strip()

    status = content.lower()
    is_active = status == "active"

    model = SystemctlModel(
        service_name="apache2",
        status=status,
        is_active=is_active
    )
    return model.model_dump()


def parse_all_commands(folder_path: str) -> dict:
    """Parse all command outputs and return combined JSON"""
    return {
        "whoami": parse_whoami(folder_path),
        "uname": parse_uname(folder_path),
        "uptime": parse_uptime(folder_path),
        "df": parse_df(folder_path),
        "systemctl_apache2": parse_systemctl(folder_path)
    }

def write_all_to_json(folder_path: str):
    """Parse all command outputs and write combined JSON to a file"""
    # Get the folder name and create output filename
    folder_name = os.path.basename(folder_path.rstrip('/\\'))
    
    # Map folder names to output filenames
    if folder_name == "pre_checks_outputs":
        output_file = "pre_checks.json"
    elif folder_name == "post_checks_outputs":
        output_file = "post_checks.json"
    else:
        output_file = f"{folder_name}.json"

    # Parse all commands
    all_results = {
        "whoami": parse_whoami(folder_path),
        "uname": parse_uname(folder_path),
        "uptime": parse_uptime(folder_path),
        "df": parse_df(folder_path),
        "systemctl_apache2": parse_systemctl(folder_path)
    }

    # Write to file (overwrites if exists)
    with open(output_file, 'w') as f:
        json.dump(all_results, f, indent=2)

    #print(f"Results written to: {output_file}")
    return all_results

if __name__ == "__main__":
    if len(sys.argv) != 2:
        #print("Usage: python output_parser.py <folder_name>")
        #print("Example: python output_parser.py pre_checks_outputs")
        sys.exit(1)

    folder_name = sys.argv[1]

    if not os.path.exists(folder_name):
        #print(f"Error: Folder '{folder_name}' does not exist")
        sys.exit(1)

    # Parse all commands and write to JSON file
    all_results = write_all_to_json(folder_name)

    # Optionally print to console as well
    #print("\n" + "=" * 60)
    #print("ALL RESULTS COMBINED:")
    #print("=" * 60)
    #print(json.dumps(all_results, indent=2))