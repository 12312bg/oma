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
    CODE_4007_USER = {"code": 4007, "msg": "无访问权限,请联系管理员"}
    # 传参data
    CODE_4051_EXCE = {"code": 4051, "msg": "传入数据不存在"}
    CODE_4052_EXCE = {"code": 4052, "msg": "传入用户ID不存在"}
    CODE_4022_EXCE = {"code": 4022, "msg": "请求参数格式错误或缺少必要参数"}
    CODE_4023_EXCE = {"code": 4022, "msg": "请求参数格值不能为空"}
    CODE_4027_EXCE = {"code": 4027, "msg": "选择数据不存在"}
    CODE_4030_EXCE = {"code": 4030, "msg": "添加的数据异常"}
    # net
    CODE_4100_EXCE = {"code": 4100, "msg": "请求存在语法错误或无效参数"}
    CODE_4101_EXCE = {"code": 4101, "msg": "创建主网络失败,请检查传参"}
    CODE_4102_EXCE = {"code": 4102, "msg": "创建子网络失败,请检查传参"}
    CODE_4104_EXCE = {"code": 4104, "msg": "资源被占用"}
    CODE_4105_EXCE = {"code": 4105, "msg": "未提供有效的身份验证凭据或凭据无效"}
    CODE_4106_EXCE = {"code": 4106, "msg": "请求的资源不存在"}
    CODE_4107_EXCE = {"code": 4107, "msg": "请求被拒绝，因为用户没有足够的权限"}
    CODE_4108_EXCE = {"code": 4108, "msg": "请求的实体过大，超过了服务器的处理能力或限制"}
    CODE_4109_EXCE = {"code": 4109, "msg": "资源被占用"}
    CODE_4110_EXCE = {"code": 4110, "msg": "服务器在处理请求时遇到了意外的错误"}
    CODE_4111_EXCE = {"code": 4111, "msg": "请求参数格式错误或缺少必要参数"}
    # cloud
    CODE_4201_EXCE = {"code": 4201, "msg": "内部认证异常"}
    # flavor
    CODE_4301_EXCE = {"code": 4301, "msg": "配置已存在"}
# @desc : 自定义异常
class IdNotExist(Exception):
    """ 查询id不存在 """

    def __init__(self, err_desc: str = "查询id不存在"):
        self.err_desc = err_desc
