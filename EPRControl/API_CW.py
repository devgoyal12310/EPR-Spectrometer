from .API_Pub import API_Pub_Interface

import requests
from typing import Optional, Dict, Any, Union
import json

class API_CW_Interface:
    def __init__(self, api_pub_instance: Optional[API_Pub_Interface] = None):
        """
        初始化CW接口控制器:param api_pub_instance: 可选的已存在的API_Pub_Interface实例,如果为None，将创建新实例
        """
        if api_pub_instance is None:
            # 创建默认配置的基础接口实例
            self.m_API_PubObj = API_Pub_Interface(base_url="http://localhost:30080",timeout=60)
        else:
            # 使用传入的已存在实例
            if not isinstance(api_pub_instance, API_Pub_Interface):
                raise TypeError("参数必须是API_Pub_Interface类型")
            self.m_API_PubObj = api_pub_instance

    def auto_tune(self, nType: int = 0, nSwitch: int = 0, fCenterFreq: float  = 0, fAtten: float  = 0) -> Dict[str, Any]:
        """
        使用 /AutoTune 自动调谐
        return: 自动调谐状态
        """
        try:
            params = {'type': nType,'switch': nSwitch,'centerfreq': fCenterFreq,'atten': fAtten}
            json_str = json.dumps(params)
            response = self.m_API_PubObj.session.post(f"{self.m_API_PubObj.base_url}/AutoTune",params=json_str,timeout=self.m_API_PubObj.timeout,headers=self.m_API_PubObj.headers)
            response.raise_for_status()
            result = response.json()
            if not isinstance(result, dict):
                raise ValueError("返回数据不是有效的JSON对象")
            return result
            
        except requests.RequestException as e:
            print(f"自动调谐失败: {str(e)}")
            return {'code':400,'message': str(e)}

    def set_param(self,json_params: Dict[str, Any]) -> Dict[str, Any]:
        """
        使用 /SetParam 自动调谐
        return: 自动调谐状态
        """
        try:
            # json_str = json.dumps(json_params)
            json_str = json.dumps(json_params, separators=(',', ':'))
            response = self.m_API_PubObj.session.post(f"{self.m_API_PubObj.base_url}/SetCWParam",params=json_str,timeout=self.m_API_PubObj.timeout,headers=self.m_API_PubObj.headers)
            response.raise_for_status()
            result = response.json()
            if not isinstance(result, dict):
                raise ValueError("返回数据不是有效的JSON对象")
            return result
            
        except requests.RequestException as e:
            print(f"设置参数失败: {str(e)}")
            return {'code':400,'message': str(e)}

