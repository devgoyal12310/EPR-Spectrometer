import time
import json
from pathlib import Path
import paramiko
from typing import List, Dict, Union, Optional

def wait_until(condition_func, timeout=200, interval=1):
    """
    循环等待直到条件函数返回True或超时
    
    :param condition_func: 条件检查函数，应返回True/False
    :param timeout: 最大等待时间(秒)
    :param interval: 检查间隔(秒)
    :return: 是否因条件满足而退出(True)或超时(False)
    """
    start_time = time.time()
    while time.time() - start_time < timeout:
        if condition_func():  # 调用条件函数
            return True
        time.sleep(interval)
    return False

def check_auto_tune_status(condition_func, timeout=200, interval=1):
    start_time = time.time()
    while time.time() - start_time < timeout:
        read_status = condition_func()
        print(read_status)
        codeStatus = read_status['code']
        if codeStatus != 200:
            time.sleep(interval)
            continue
        auto_tune_step = read_status['message']['AutoTuneStep']
        if 'Err' in auto_tune_step:
            return False
        
        auto_tune_switch = read_status['message']['AutoTuneSwitch']
        auto_tune_progress = read_status['message']['AutoTuneProgress']
        # 如果需要将 AutoTuneSwitch 转换为布尔值
        auto_tune_switch_bool = auto_tune_switch.lower() == 'true'
        print(f"AutoTuneSwitch (boolean): {auto_tune_switch_bool}")
        # 如果需要提取 AutoTuneProgress 的数值部分（去掉百分号）
        auto_tune_progress_value = float(auto_tune_progress.strip('%'))
        print(f"AutoTuneProgress (value): {auto_tune_progress_value}")
        if codeStatus == 200 and auto_tune_progress_value >= 100:
            return True
        time.sleep(interval)
    return False

def check_start_experiment_status(condition_func):
    read_status = condition_func()
    print(read_status)
    codeStatus = read_status['code']
    connectStatus = read_status['message']['ConnectStatus']
    activeStatus = read_status['message']['ActiveStatus']  
    tuningStatus = read_status['message']['TuneStatus'] 
    if codeStatus == 200 and connectStatus.lower() == 'true' and activeStatus.lower() == 'true' and tuningStatus.lower() == 'operate':
        return True
    return False

"""检查json的格式是否正确"""
def is_valid_json(json_str: str) -> bool:
    try:
        json.loads(json_str)  # 尝试解析 JSON
        return True
    except json.JSONDecodeError:
        return False

"""检查文件是否存在且是合法的 JSON"""
def check_json_file(file_path: str) -> bool:
    path = Path(file_path)
    if not path.exists():
        return False
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            json.load(f)
        return True
    except json.JSONDecodeError:
        return False



"""
通过SFTP上传文件到远程主机,windows配置:1. 两台互传的主机开启OpenSSH 服务器(如不存在，需要手动添加) 2. 查看22端口是否监听状态 netstat -ano|findstr :22
Args:
    host: 远程主机IP或域名
    username: SSH用户名
    password: SSH密码（如果使用密钥认证，则传None）
    remote_path: 远程文件路径（如 /path/to/remote.txt）
    local_path: 本地文件路径（如 C:/local.txt）
    port: SSH端口，默认22
    timeout: 连接超时时间（秒），默认10
    key_filename: 可选，私钥文件路径（如 ~/.ssh/id_rsa）
Returns:
    bool: 是否上传成功
Raises:
    ValueError: 当本地文件不存在时
"""
def sftp_upload_file(host: str,username: str,password: str,remote_path: Union[str, Path],local_path: Union[str, Path],port: int = 22,timeout: int = 60,key_filename: Optional[str] = None) -> bool:
    # 转换路径对象为字符串
    local_path = str(local_path)
    remote_path = str(remote_path)
    
    if not Path(local_path).exists():
        raise ValueError(f"本地文件不存在: {local_path}")
    
    transport = None
    sftp = None
    try:
        transport = paramiko.Transport((host, port))
        transport.banner_timeout = timeout
        
        if key_filename:
            private_key = paramiko.RSAKey.from_private_key_file(key_filename)
            transport.connect(username=username, pkey=private_key)
        else:
            transport.connect(username=username, password=password)
        sftp = paramiko.SFTPClient.from_transport(transport)

        sftp.put(local_path, remote_path)
        print(f"文件上传成功: {local_path} -> {host}:{remote_path}")
        return True
        
    except paramiko.AuthenticationException:
        print("认证失败：用户名或密码错误")
    except paramiko.SSHException as e:
        print(f"SSH连接错误: {str(e)}")
    except FileNotFoundError:
        print(f"远程路径不存在或不可写: {remote_path}")
    except Exception as e:
        print(f"未知错误: {str(e)}")
    finally:
        # 确保关闭连接
        if sftp:
            sftp.close()
        if transport:
            transport.close()
    
    return False

"""
#从SFTP服务器下载文件
"""
def sftp_download_file(host: str,username: str,password: str,remote_path: Union[str, Path],local_path: Union[str, Path],port: int = 22,timeout: int = 60,key_filename: Optional[str] = None) -> bool:
    local_path = str(local_path)
    remote_path = str(remote_path)
    local_dir = Path(local_path).parent
    if not local_dir.exists():
        local_dir.mkdir(parents=True, exist_ok=True)
    
    transport = None
    sftp = None
    
    try:
        transport = paramiko.Transport((host, port))
        transport.banner_timeout = timeout
        
        if key_filename:
            private_key = paramiko.RSAKey.from_private_key_file(key_filename)
            transport.connect(username=username, pkey=private_key)
        else:
            transport.connect(username=username, password=password)
        
        sftp = paramiko.SFTPClient.from_transport(transport)
        
        sftp.get(remote_path, local_path)
        print(f"文件下载成功: {host}:{remote_path} -> {local_path}")
        return True
        
    except paramiko.AuthenticationException:
        print("认证失败：用户名或密码错误")
    except paramiko.SSHException as e:
        print(f"SSH连接错误: {str(e)}")
    except FileNotFoundError:
        print(f"远程文件不存在: {remote_path}")
    except Exception as e:
        print(f"未知错误: {str(e)}")
    finally:
        if sftp:
            sftp.close()
        if transport:
            transport.close()
    
    return False

"""
【更新模块序列】
1. 更新 AWGPhaseCycleData
更新 phaseCycleData
更新 Acquisition_Trigger
更新 OneSource
更新 AWGChannel
"""
class PulseSequenceEditor:
    def __init__(self, template_path: Union[str, Path]):
        self.template_path = Path(template_path)
        with open(self.template_path, "r", encoding="utf-8") as f:
            self.data = json.load(f)

    def update_awg_phase_cycle(self, new_data: List[Dict]) -> None:
        self.data["pulses"]["AWGPhaseCycleData"] = new_data

    def update_phase_cycle_data(self, new_data: List[Dict]) -> None:
        self.data["pulses"]["phaseCycleData"] = new_data

    def update_acquisition_trigger(self, new_data: Dict) -> None:
        self.data["pulses"]["pulseData"]["Acquisition_Trigger"] = new_data

    def update_one_source(self, new_data: List[Dict]) -> None:
        self.data["pulses"]["pulseData"]["OneSource"] = new_data

    def update_awg_channel(self, new_data: List[Dict]) -> None:
        self.data["pulses"]["pulseData"]["AWGChannel"] = new_data

    def get_json(self, indent: Optional[int] = 4) -> str:
        return json.dumps(self.data, indent=indent, ensure_ascii=False)

    """保存修改后的 JSON 到新文件"""
    def save_to_file(self, output_path: Union[str, Path]) -> None:
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(self.data, f, indent=4, ensure_ascii=False)