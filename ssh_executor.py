from netmiko import ConnectHandler
import os
import sys

def run_linux_checks(output_dir: str):
    """
    Connects to a Linux device using Netmiko,
    runs predefined commands, and stores outputs
    in the given output directory.
    """

    device = {
        "device_type": "linux",
        "host": "172.20.6.216",
        "username": "dheer",
        "password": "jnjnuh",
        "fast_cli": False,
    }

    commands = [
        "whoami",
        "uname -a",
        "uptime",
        "df -h",
        "systemctl is-active apache2",
    ]

    # Check if output directory exists; if not, create it
    if os.path.isdir(output_dir):
        #print(f"[INFO] Using existing folder: {output_dir}")
        pass  # Added pass statement
    else:
        os.makedirs(output_dir)
        #print(f"[INFO] Created folder: {output_dir}")

    net_connect = ConnectHandler(**device)

    try:
        for cmd in commands:
            output = net_connect.send_command(cmd)

            filename = cmd.replace(" ", "_") + ".txt"
            filepath = os.path.join(output_dir, filename)

            with open(filepath, "w", encoding="utf-8") as f:
                f.write(output)

            # #print(f"\n=== {cmd} ===")
            # #print(output)

    finally:
        net_connect.disconnect()

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "0":
        run_linux_checks("pre_checks_outputs")
    elif len(sys.argv) > 1 and sys.argv[1] == "1":
        run_linux_checks("post_checks_outputs")
