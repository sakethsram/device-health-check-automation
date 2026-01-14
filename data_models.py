from pydantic import BaseModel
from typing import List, Optional


class WhoamiModel(BaseModel):
    """Model for whoami command output"""
    username: str


class UnameModel(BaseModel):
    """Model for uname -a command output"""
    kernel_name: str
    hostname: str
    kernel_release: str
    kernel_version: str
    machine: str
    processor: str
    hardware_platform: str
    operating_system: str
    raw_output: str


class UptimeModel(BaseModel):
    """Model for uptime command output"""
    current_time: str
    uptime_duration: str
    users_count: int
    load_average_1min: float
    load_average_5min: float
    load_average_15min: float
    raw_output: str


class DiskUsageEntry(BaseModel):
    """Model for a single disk entry in df -h output"""
    filesystem: str
    size: str
    used: str
    available: str
    use_percent: str
    mounted_on: str


class DfModel(BaseModel):
    """Model for df -h command output"""
    filesystems: List[DiskUsageEntry]
    total_entries: int


class SystemctlModel(BaseModel):
    """Model for systemctl is-active command output"""
    service_name: str
    status: str
    is_active: bool


class AllCommandsModel(BaseModel):
    """Model for all commands combined"""
    whoami: WhoamiModel
    uname: UnameModel
    uptime: UptimeModel
    df: DfModel
    systemctl_apache2: SystemctlModel


class ComparisonResultModel(BaseModel):
    """Model for comparison results between pre and post checks"""
    whoami: bool
    uname: bool
    uptime: bool
    df: bool
    systemctl_apache2: bool