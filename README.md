# SSH Automation - Network Device Upgrade POC

## Overview

This is a **Proof of Concept (POC)** for automating network device upgrades. The project demonstrates automated pre/post-check verification using SSH connections to Linux devices, providing a foundation for building a comprehensive network device upgrade workflow.

## Purpose

This POC serves as a **starter kit** to explore and validate the approach for:
- Automated SSH connectivity to network devices
- Running health checks before and after maintenance operations
- Parsing and structuring command outputs
- Comparing system states to verify successful upgrades
- Generating automated reports for audit trails

## Project Structure

```
ssh_automation/
├── ssh_executor.py          # SSH connection & command execution
├── data_models.py           # Pydantic models for data validation
├── output_parser.py         # Output parsing & JSON generation
├── state_comparator.py      # Pre/post comparison logic
├── excel_reporter.py        # Excel report generation
├── workflow.sh          # Main workflow execution script
├── cleanup.sh               # Cleanup script
├── full_workflow.sh         # Complete end-to-end workflow
├── requirements.txt         # Python dependencies
├── .gitignore               # Git ignore rules
└── README.md                # This file
```

## Workflow

### 1. **Pre-Checks** (`ssh_executor.py`)
- Connects to remote Linux device via SSH (using Netmiko)
- Executes health check commands:
  - `whoami` - Current user verification
  - `uname -a` - System information
  - `uptime` - System uptime and load
  - `df -h` - Disk usage
  - `systemctl is-active apache2` - Service status
- Saves outputs to `pre_checks_outputs/` directory

### 2. **Maintenance Operation**
- Simulated by starting Apache2 service
- In production, this would be the actual upgrade/change operation

### 3. **Post-Checks** (`ssh_executor.py`)
- Runs identical commands after the maintenance
- Saves outputs to `post_checks_outputs/` directory

### 4. **Parsing** (`output_parser.py`)
- Converts raw command outputs into structured JSON format
- Uses Pydantic models for data validation
- Generates:
  - `pre_checks.json`
  - `post_checks.json`

### 5. **Comparison** (`state_comparator.py`)
- Compares pre and post check data
- Validates that critical parameters remain unchanged:
  - System identity (hostname, kernel, OS)
  - User context
  - Disk filesystems (size, mount points)
  - Service states
- Returns boolean results for each check

### 6. **Reporting** (`excel_reporter.py`)
- Generates Excel report (`upgrade_validation_report.xlsx`)
- Color-codes failed comparisons in red
- Provides side-by-side view of pre/post states

## Usage

### Quick Start

```bash
# Complete workflow (reset + run)
./full_workflow.sh
```

### Individual Operations

```bash
# Clean previous outputs
./cleanup.sh

# Run the complete test workflow
./workflow.sh
```

### Manual Execution

```bash
# Run pre-checks
python ssh_executor.py 0

# Perform maintenance (example)
sudo systemctl start apache2

# Run post-checks
python ssh_executor.py 1

# Parse outputs
python output_parser.py pre_checks_outputs
python output_parser.py post_checks_outputs

# Compare results
python state_comparator.py

# Generate report
python excel_reporter.py
```

## Key Components

### Device Configuration
Currently configured for a test Linux device:
```python
device = {
    "device_type": "linux",
    "host": "172.20.6.216",
    "username": "dheer",
    "password": "jnjnuh",
}
```

### Supported Commands
The POC currently supports 5 commands, but the architecture is **extensible**:
- Add new commands in `ssh_executor.py`
- Create corresponding models in `data_models.py`
- Add parsers in `output_parser.py`
- Update comparison logic in `state_comparator.py`

## Dependencies

```bash
pip install -r requirements.txt
```

**requirements.txt contents:**
```
netmiko==4.3.0
pydantic==2.5.3
openpyxl==3.1.2
```

## Git Configuration

The project includes a `.gitignore` file to exclude:
- Python cache files (`__pycache__/`, `*.pyc`)
- Output directories (`pre_checks_outputs/`, `post_checks_outputs/`)
- Generated files (`*.json`, `*.xlsx`)
- Virtual environments (`venv/`, `ssh_automation/`)
- IDE settings (`.vscode/`, `.idea/`)
- Credentials (`.env`, `config.ini`)

**Note**: Update device credentials in `ssh_executor.py` or use environment variables before committing.

## Output Files

| File | Description |
|------|-------------|
| `pre_checks_outputs/` | Raw command outputs before maintenance |
| `post_checks_outputs/` | Raw command outputs after maintenance |
| `pre_checks.json` | Structured pre-check data |
| `post_checks.json` | Structured post-check data |
| `upgrade_validation_report.xlsx` | Final comparison report |

## Current Limitations & Future Enhancements

### Current Scope
- Single Linux device
- Fixed set of commands
- Basic service state validation

### Future Roadmap
1. **Multi-Device Support**: Parallel execution across multiple network devices
2. **Network Device Types**: Support for Cisco IOS, Juniper, etc. (via Netmiko)
3. **Advanced Comparisons**: 
   - Threshold-based checks (e.g., disk usage within 5%)
   - Time-aware comparisons (uptime expected to change)
4. **Configuration Backup**: Pre/post config dumps
5. **Rollback Capability**: Automated rollback on failed checks
6. **Enhanced Reporting**: 
   - HTML dashboards
   - Email notifications
   - Integration with ticketing systems
7. **Error Handling**: Retry logic, timeout management, connection pooling

## POC Validation Checklist

✅ SSH connectivity established successfully  
✅ Commands executed and outputs captured  
✅ Outputs parsed into structured format  
✅ Comparison logic validates state changes  
✅ Excel report generated with visual indicators  
✅ Workflow automation via shell scripts  
✅ Clean separation of concerns (parsing, comparison, reporting)  

## Next Steps for Production

1. **Security**: Move credentials to environment variables or secrets management
2. **Scalability**: Implement device inventory management
3. **Logging**: Add comprehensive logging framework
4. **Testing**: Unit tests for parsers and comparators
5. **Documentation**: API documentation for models and functions
6. **CI/CD**: Integration with deployment pipelines

## Notes for Team Lead

This POC demonstrates the **core automation framework** needed for network device upgrades. The modular design allows easy extension to support:
- Different device types (routers, switches, firewalls)
- Custom command sets per device type
- Flexible comparison rules
- Multiple reporting formats

The approach validates that we can:
1. Reliably connect and execute commands remotely
2. Capture and structure outputs programmatically
3. Perform automated validation of system state
4. Generate audit-ready reports

**Recommended Next Phase**: Extend to actual network devices (Cisco/Juniper) and implement configuration management workflows.

---

**Author**: Saketh  
**Environment**: WSL2 Ubuntu on Windows  
**Last Updated**: January 14, 2026