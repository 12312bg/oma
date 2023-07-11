class ExceptionStatus:
    """自定义异常状态值"""
    CODE_2000_Success = {"code": 2000, "msg": "Success"}
    # 用户认证
    CODE_4001_EXCE = {"code": 4001, "msg": "无认证"}
    CODE_4002_USER = {"code": 4002, "msg": "用户或密码错误"}
    CODE_4003_USER = {"code": 4003, "msg": "当前用户未激活"}
    CODE_4004_USER = {"code": 4004, "msg": "当前用户不存在"}
    CODE_4005_USER = {"code": 4005, "msg": "用户认证失败"}
    CODE_4006_USER = {"code": 4006, "msg": "两次密码不一致"}
    # 传参
    CODE_4051_EXCE = {"code": 4051, "msg": "传入数据不存在"}
    CODE_4052_EXCE = {"code": 4052, "msg": "传入用户ID不存在"}
    CODE_4022_EXCE = {"code": 4022, "msg": "请求参数格式错误或缺少必要参数"}
    CODE_4023_EXCE = {"code": 4022, "msg": "请求参数格值不能为空"}
    CODE_4024_EXCE = {"code": 4024, "msg": "基因不能为空"}
    CODE_4025_EXCE = {"code": 4025, "msg": "基因集已存在"}
    CODE_4026_EXCE = {"code": 4026, "msg": "选择基因为空"}
    CODE_4027_EXCE = {"code": 4027, "msg": "选择数据不存在"}
    CODE_4028_EXCE = {"code": 4028, "msg": "项目名称已存在"}
    CODE_4030_EXCE = {"code": 4030, "msg": "添加的数据异常"}
    CODE_4034_EXCE = {"code": 4034, "msg": "无任务结果"}


# @desc : 自定义异常
class IdNotExist(Exception):
    """ 查询id不存在 """

    def __init__(self, err_desc: str = "查询id不存在"):
        self.err_desc = err_desc
