from EPRControl.API_Pub import API_Pub_Interface
from EPRControl.API_CW import API_CW_Interface

import time

class EPRAPI:

    def __init__(self):
        self._API_Pub_obj = API_Pub_Interface(base_url="http://localhost:30080", timeout=60)
        self._API_CW_obj = API_CW_Interface(self._API_Pub_obj)

    def set_freq_field(self,mw_freq,b_field,atten):
        paramObj_Pub = {"Field": b_field, "UserDefined_Freq": mw_freq, "UserDefined_Atten": atten }
        result = self._API_CW_obj.set_param(paramObj_Pub)
        print('Parameters set to: ', result)

        result = self._API_Pub_obj.read_status()
        print('Final Value ', result)

