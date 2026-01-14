import json
import sys
from data_models import (
    WhoamiModel,
    UnameModel,
    UptimeModel,
    DfModel,
    SystemctlModel,
    AllCommandsModel,
    ComparisonResultModel
)


def load_json_file(file_path: str) -> dict:
    """Load JSON file and return as dictionary"""
    with open(file_path, 'r') as f:
        return json.load(f)


def compare_whoami(pre: dict, post: dict) -> bool:
    """Compare whoami outputs"""
    pre_model = WhoamiModel(**pre)
    post_model = WhoamiModel(**post)

    if pre_model.username != post_model.username:
        return False
    return True


def compare_uname(pre: dict, post: dict) -> bool:
    """Compare uname outputs"""
    pre_model = UnameModel(**pre)
    post_model = UnameModel(**post)

    # Compare key fields
    if (pre_model.kernel_name != post_model.kernel_name or
        pre_model.hostname != post_model.hostname or
        pre_model.kernel_release != post_model.kernel_release or
        pre_model.machine != post_model.machine or
        pre_model.operating_system != post_model.operating_system):
        return False
    return True


def compare_uptime(pre: dict, post: dict) -> bool:
    """Compare uptime outputs"""
    pre_model = UptimeModel(**pre)
    post_model = UptimeModel(**post)

    # Compare users count and load averages (uptime duration and current time will always change)
    if (pre_model.users_count != post_model.users_count or
        abs(pre_model.load_average_1min - post_model.load_average_1min) > 0.01 or
        abs(pre_model.load_average_5min - post_model.load_average_5min) > 0.01 or
        abs(pre_model.load_average_15min - post_model.load_average_15min) > 0.01):
        return False
    return True


def compare_df(pre: dict, post: dict) -> bool:
    """Compare df -h outputs"""
    pre_model = DfModel(**pre)
    post_model = DfModel(**post)

    # Check if number of filesystems changed
    if pre_model.total_entries != post_model.total_entries:
        return False

    # Create dictionaries keyed by filesystem for easier comparison
    pre_fs = {fs.filesystem: fs for fs in pre_model.filesystems}
    post_fs = {fs.filesystem: fs for fs in post_model.filesystems}

    # Check if filesystems are the same
    if set(pre_fs.keys()) != set(post_fs.keys()):
        return False

    # Compare each filesystem's usage
    for filesystem in pre_fs:
        pre_entry = pre_fs[filesystem]
        post_entry = post_fs[filesystem]

        if (pre_entry.size != post_entry.size or
            pre_entry.used != post_entry.used or
            pre_entry.available != post_entry.available or
            pre_entry.use_percent != post_entry.use_percent or
            pre_entry.mounted_on != post_entry.mounted_on):
            return False

    return True


def compare_systemctl(pre: dict, post: dict) -> bool:
    """Compare systemctl outputs"""
    pre_model = SystemctlModel(**pre)
    post_model = SystemctlModel(**post)

    if (pre_model.status != post_model.status or
        pre_model.is_active != post_model.is_active):
        return False
    return True

def compare_all(pre_json_path: str, post_json_path: str) -> dict:
    """Compare all commands between pre and post checks"""
    # Load JSON files
    pre_data = load_json_file(pre_json_path)
    post_data = load_json_file(post_json_path)

    # Compare each command
    comparison_results = {
        "whoami": compare_whoami(pre_data["whoami"], post_data["whoami"]),
        "uname": compare_uname(pre_data["uname"], post_data["uname"]),
        "uptime": compare_uptime(pre_data["uptime"], post_data["uptime"]),
        "df": compare_df(pre_data["df"], post_data["df"]),
        "systemctl_apache2": compare_systemctl(pre_data["systemctl_apache2"], post_data["systemctl_apache2"])
    }

    # Skip Pydantic validation and return the boolean dictionary directly
    return comparison_results

if __name__ == "__main__":
    comparison_result = compare_all("pre_checks.json", "post_checks.json")
    print(comparison_result)