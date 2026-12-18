import requests
from typing import Optional, Dict, Any, Union
import json

class API_Pub_Interface:
    """
    实验接口客户端封装类
    """
    def __init__(self, base_url: str = "http://localhost:30080", timeout: int = 10):
        """
        初始化实验客户端
        :param base_url: 基础 URL，默认为 http://localhost:30080
        :param timeout: 请求超时时间（秒），默认为 10
        """
        self.base_url = base_url.rstrip('/')
        self.timeout = timeout
        self.headers = {'Content-Type': 'application/json'}
        self.session = requests.Session()
        self._connected = False
    
    def connect(self) -> Dict[str, Any]:
        """
        使用 /Connect 接口连接到服务器
        :return: 连接是否成功
        """
        try:
            response = self.session.post(f"{self.base_url}/Connect",timeout=self.timeout,headers=self.headers)
            response.raise_for_status()
            result = response.json()
            if not isinstance(result, dict):
                raise ValueError("返回数据不是有效的JSON对象")
            self._connected = True
            return result
            
        except requests.RequestException as e:
            print(f"连接失败: {str(e)}")
            self._connected = False
            return {'code':400,'message': str(e)}
    
    def disconnect(self) -> Dict[str, Any]:
        """
        使用/DisConnect断开连接
        return: 是否成功断开
        """
        try:
            # 如果有专门的断开连接接口，可以这样实现
            response = self.session.post(f"{self.base_url}/DisConnect")
            result = response.json()
            if not isinstance(result, dict):
                raise ValueError("返回数据不是有效的JSON对象")
            self._connected = False
            return result
        except Exception as e:
            print(f"断开连接时出错: {str(e)}")
            return {'code':400,'message': str(e)}

    def activate(self) -> Dict[str, Any]:
        """
        使用/Active激活
        return: 激活是否成功
        """
        try:
            response = self.session.post(f"{self.base_url}/Active",timeout=self.timeout)
            response.raise_for_status()
            result = response.json()
            if not isinstance(result, dict):
                raise ValueError("返回数据不是有效的JSON对象")
            self._active = True
            return result
        except requests.RequestException as e:
            print(f"激活失败: {str(e)}")
            self._active = False
            return {'code':400,'message': str(e)}
    
    def create_new_experiment(self, type: str='CW',first_dim: int = 0, second_dim: int = 0) -> Dict[str, Any]:
        """
        使用 /NewExperiment 创建新实验
        return: 返回是否创建成功
        """
        try:
            params = {"type":type,"FirstDim": first_dim,"SecondDim": second_dim}
            json_str = json.dumps(params)
            response = self.session.post(f"{self.base_url}/NewExperiment",params=json_str,timeout=self.timeout,headers=self.headers)
            response.raise_for_status()
            result = response.json()
            if not isinstance(result, dict):
                raise ValueError("返回数据不是有效的JSON对象")
            return result
            
        except requests.RequestException as e:
            print(f"连接失败: {str(e)}")
            return {'code':400,'message': str(e)}

    def read_status(self)-> Dict[str, Any]:
        """
        使用 /ReadStatus 读取系统信息
        return: 返回系统状态信息
        """
        try:
            response = self.session.get(f"{self.base_url}/ReadStatus",timeout=self.timeout)
            response.raise_for_status()
            result = response.json()
            if not isinstance(result, dict):
                raise ValueError("返回数据不是有效的JSON对象")
            return result
            
        except requests.RequestException as e:
            print(f"读取信息失败: {str(e)}")
            return {'code':400,'message': str(e)}

    def disactive(self) -> Dict[str, Any]:
        """
        使用/DisActive 取消激活
        return: 取消激活是否成功
        """
        if not self._connected or not self._active:
            return {'code':400,'message': '未连接或未激活，无法取消激活'}
            
        try:
            response = self.session.post(
                f"{self.base_url}/DisActive",
                timeout=self.timeout
            )
            result = response.json()
            if not isinstance(result, dict):
                raise ValueError("返回数据不是有效的JSON对象")
            self._active = False
            return result
        except requests.RequestException as e:
            print(f"取消激活失败: {str(e)}")
            return {'code':400,'message': str(e)}

    def start_experiment(self)-> Dict[str, Any]:
        """
        使用 /Start 开启实验
        return: 返回开启实验信息
        """
        try:
            response = self.session.post(f"{self.base_url}/Start",timeout=self.timeout)
            response.raise_for_status()
            result = response.json()
            if not isinstance(result, dict):
                raise ValueError("返回数据不是有效的JSON对象")
            return result
            
        except requests.RequestException as e:
            print(f"开启失败: {str(e)}")
            return {'code':400,'message': str(e)}

    def stop_experiment(self)-> Dict[str, Any]:
        """
        使用 /Stop 开启实验
        return: 返回停止实验信息
        """
        try:
            response = self.session.post(f"{self.base_url}/Stop",timeout=self.timeout)
            response.raise_for_status()
            result = response.json()
            if not isinstance(result, dict):
                raise ValueError("返回数据不是有效的JSON对象")
            return result
            
        except requests.RequestException as e:
            print(f"停止失败: {str(e)}")
            return {'code':400,'message': str(e)}

    def read_data(self, nType: int = 0)-> Dict[str, Any]:
        """
        使用 /ReadData 读取系统信息
        return: 返回系统状态信息
        """
        try:
            params = {}
            params['dealflag'] = nType
            json_str = json.dumps(params)
            response = self.session.get(f"{self.base_url}/ReadData",params=json_str,timeout=self.timeout,headers=self.headers)
            response.raise_for_status()
            result = response.json()
            if not isinstance(result, dict):
                raise ValueError("返回数据不是有效的JSON对象")
            return result
            
        except requests.RequestException as e:
            print(f"获取实验数据失败: {str(e)}")
            return {'code':400,'message': str(e)}

    def is_connected(self) -> bool:
        """
        检查是否已连接
        :return: 连接状态
        """
        return self._connected
    
    def __del__(self):
        """析构函数，确保取消激活和连接被关闭"""
        print('测试完成,退出远程控制')