from EPRControl.API_Pub import API_Pub_Interface
from EPRControl.API_CW import API_CW_Interface


def main():
    _API_Pub_obj = API_Pub_Interface(base_url="http://localhost:30080", timeout=60)
    _API_CW_obj = API_CW_Interface(_API_Pub_obj)


    paramObj_Pub = {"Field":2283, "UserDefined_Freq": 9.5625, "UserDefined_Atten": 0 }
    result = _API_CW_obj.set_param(paramObj_Pub)
    print('设置参数:', result)

    result = _API_Pub_obj.read_status()
    print('获取参数:', result)


main()
