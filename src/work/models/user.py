"""企业微信用户的数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import JSONObject, JSONValue
from ...core.models import StatusResponse as StatusResponse


class CheckMemberAuthBody(TypedDict, total=False):
    """查询成员用户是否已授权的 JSON 业务字段.

    Attributes:
        open_user_id: 用户的开放标识。协议字段为 open_userid。
    """

    open_user_id: Annotated[str, Field(alias="open_userid")]


class CheckMemberAuthResponse(StatusResponse):
    """查询成员用户是否已授权的返回字段.

    Attributes:
        is_member_auth: 成员授权模式下，该成员已授权。
    """

    is_member_auth: JSONValue = Field(None, description="成员授权模式下，该成员已授权")


class ConvertToOpenIdResponse(StatusResponse):
    """userid转openid的返回字段.

    Attributes:
        open_id: 企业微信成员userid对应的openid。
    """

    open_id: JSONValue = Field(
        None, alias="openid", description="企业微信成员userid对应的openid"
    )


class ConvertToUserIdResponse(StatusResponse):
    """openid转userid的返回字段.

    Attributes:
        user_id: 该openid在企业微信对应的成员userid。
    """

    user_id: JSONValue = Field(
        None, alias="userid", description="该openid在企业微信对应的成员userid"
    )


class CreateBody(TypedDict, total=False):
    """创建成员的 JSON 业务字段.

    Attributes:
        alias: 别名。
        mobile: 手机号。
        department: 部门。
        order: 顺序。
        position: 职位。
        gender: 性别。
        email: 邮箱地址。
        biz_mail: 企业邮箱。
        is_leader_in_dept: 是否为部门负责人。
        direct_leader: 直属上级。
        enable: 是否启用。
        avatar_media_id: 头像素材 ID。协议字段为 avatar_mediaid。
        telephone: 联系电话。
        address: 地址。
        main_department: 主部门。
        ext_attr: 扩展属性。协议字段为 extattr。
        to_invite: 是否向新成员发送邀请。
        external_position: 对外职务。
        external_profile: 对外信息。
    """

    alias: Optional[str]
    mobile: Optional[str]
    department: list[int]
    order: list[int]
    position: Optional[str]
    gender: Optional[str]
    email: Optional[str]
    biz_mail: Optional[str]
    is_leader_in_dept: list[int]
    direct_leader: list[str]
    enable: Optional[int]
    avatar_media_id: Annotated[Optional[str], Field(alias="avatar_mediaid")]
    telephone: Optional[str]
    address: Optional[str]
    main_department: Optional[int]
    ext_attr: Annotated[JSONObject, Field(alias="extattr")]
    to_invite: Optional[bool]
    external_position: Optional[str]
    external_profile: JSONObject


class CreateResponse(StatusResponse):
    """创建成员的返回字段.

    Attributes:
        created_department_list: 因填写不存在的部门，新增的部门列表。
    """

    created_department_list: JSONValue = Field(
        None, description="因填写不存在的部门，新增的部门列表"
    )


class GetResponse(StatusResponse):
    """读取成员的返回字段.

    Attributes:
        user_id: 成员UserID。协议字段为 userid。
        name: 成员名称。
        department: 成员所属部门id列表，仅返回该应用有查看权限的部门id。
        order: 部门内的排序值，默认为0。
        position: 职务信息。
        mobile: 手机号码，代开发自建应用需要管理员授权且成员oauth2授权获取。
        gender: 性别。
        email: 邮箱，代开发自建应用需要管理员授权且成员oauth2授权获取。
        biz_mail: 企业邮箱，代开发自建应用需要管理员授权且成员oauth2授权获取。
        is_leader_in_dept: 表示在所在的部门内是否为部门负责人，数量与department一致。
        direct_leader: 直属上级UserID，返回在应用可见范围内的直属上级列表，最多有1个直属上级。
        avatar: 头像url。
        thumb_avatar: 头像缩略图url。
        telephone: 座机。
        alias: 别名。
        address: 地址。
        open_user_id: 全局唯一。协议字段为 open_userid。
        main_department: 主部门，仅当应用对主部门有查看权限时返回。
        ext_attr: 扩展属性，字段详见成员扩展属性。协议字段为 extattr。
        status: 激活状态: 1=已激活，2=已禁用，4=未激活，5=退出企业。
        qr_code: 员工个人二维码，扫描可添加为外部联系人(注意返回的是一个url，可在浏览器上打开该url以展示二维码)。
        external_position: 对外职务，如果设置了该值，则以此作为对外展示的职务，否则以position来展示。
        external_profile: 成员对外属性，字段详情见对外属性。
    """

    user_id: JSONValue = Field(None, alias="userid", description="成员UserID")
    name: JSONValue = Field(None, description="成员名称")
    department: JSONValue = Field(
        None, description="成员所属部门id列表，仅返回该应用有查看权限的部门id"
    )
    order: JSONValue = Field(None, description="部门内的排序值，默认为0")
    position: JSONValue = Field(None, description="职务信息")
    mobile: JSONValue = Field(
        None, description="手机号码，代开发自建应用需要管理员授权且成员oauth2授权获取"
    )
    gender: JSONValue = Field(None, description="性别")
    email: JSONValue = Field(
        None, description="邮箱，代开发自建应用需要管理员授权且成员oauth2授权获取"
    )
    biz_mail: JSONValue = Field(
        None, description="企业邮箱，代开发自建应用需要管理员授权且成员oauth2授权获取"
    )
    is_leader_in_dept: JSONValue = Field(
        None, description="表示在所在的部门内是否为部门负责人，数量与department一致"
    )
    direct_leader: JSONValue = Field(
        None,
        description="直属上级UserID，返回在应用可见范围内的直属上级列表，最多有1个直属上级",
    )
    avatar: JSONValue = Field(None, description="头像url")
    thumb_avatar: JSONValue = Field(None, description="头像缩略图url")
    telephone: JSONValue = Field(None, description="座机")
    alias: JSONValue = Field(None, description="别名")
    address: JSONValue = Field(None, description="地址")
    open_user_id: JSONValue = Field(None, alias="open_userid", description="全局唯一")
    main_department: JSONValue = Field(
        None, description="主部门，仅当应用对主部门有查看权限时返回"
    )
    ext_attr: JSONValue = Field(
        None, alias="extattr", description="扩展属性，字段详见成员扩展属性"
    )
    status: JSONValue = Field(
        None, description="激活状态: 1=已激活，2=已禁用，4=未激活，5=退出企业"
    )
    qr_code: JSONValue = Field(
        None,
        description="员工个人二维码，扫描可添加为外部联系人(注意返回的是一个url，可在浏览器上打开该url以展示二维码)",
    )
    external_position: JSONValue = Field(
        None,
        description="对外职务，如果设置了该值，则以此作为对外展示的职务，否则以position来展示",
    )
    external_profile: JSONValue = Field(
        None, description="成员对外属性，字段详情见对外属性"
    )


class GetUserIdByEmailBody(TypedDict, total=False):
    """邮箱获取userid的 JSON 业务字段.

    Attributes:
        email: 邮箱地址。
        email_type: 邮件类型。
    """

    email: Required[str]
    email_type: int


class GetUserIdByEmailResponse(StatusResponse):
    """邮箱获取userid的返回字段.

    Attributes:
        user_id: 成员UserID。协议字段为 userid。
    """

    user_id: JSONValue = Field(None, alias="userid", description="成员UserID")


class GetUserIdBody(TypedDict, total=False):
    """手机号获取userid的 JSON 业务字段.

    Attributes:
        mobile: 手机号。
    """

    mobile: Required[str]


class GetUserIdResponse(StatusResponse):
    """手机号获取userid的返回字段.

    Attributes:
        user_id: 成员UserID。协议字段为 userid。
    """

    user_id: JSONValue = Field(None, alias="userid", description="成员UserID")


class GetUserInfoResponse(StatusResponse):
    """通过授权码获取企业成员身份的返回字段.

    Attributes:
        user_id: 成员UserID。协议字段为 UserId。
    """

    user_id: JSONValue = Field(None, alias="UserId", description="成员UserID")


class ListIdBody(TypedDict, total=False):
    """获取成员ID列表的 JSON 业务字段.

    Attributes:
        cursor: 分页游标。
        limit: 每页返回数量上限。
    """

    cursor: str
    limit: int


class ListIdResponse(StatusResponse):
    """获取成员ID列表的返回字段.

    Attributes:
        next_cursor: 分页游标，下次请求时填写以获取之后分页的记录。
        dept_user: 用户-部门关系列表。
    """

    next_cursor: JSONValue = Field(
        None, description="分页游标，下次请求时填写以获取之后分页的记录"
    )
    dept_user: JSONValue = Field(None, description="用户-部门关系列表")


class ListMemberAuthBody(TypedDict, total=False):
    """获取成员授权列表的 JSON 业务字段.

    Attributes:
        cursor: 分页游标。
        limit: 每页返回数量上限。
    """

    cursor: str
    limit: int


class ListMemberAuthResponse(StatusResponse):
    """获取成员授权列表的返回字段.

    Attributes:
        next_cursor: 当前数据最后一个key值，如果下次调用带上该值则从该key值往后拉，用于实现分页拉取，返回空字符串代表已经是最后一页。
        member_auth_list: 成员授权列表。
    """

    next_cursor: JSONValue = Field(
        None,
        description="当前数据最后一个key值，如果下次调用带上该值则从该key值往后拉，用于实现分页拉取，返回空字符串代表已经是最后一页",
    )
    member_auth_list: JSONValue = Field(None, description="成员授权列表")


class ListResponse(StatusResponse):
    """获取部门成员详情的返回字段.

    Attributes:
        user_list: 成员列表。协议字段为 userlist。
    """

    user_list: JSONValue = Field(None, alias="userlist", description="成员列表")


class ListSelectedTicketUserBody(TypedDict, total=False):
    """获取选人ticket对应的用户的 JSON 业务字段.

    Attributes:
        selected_ticket: 选中的票据。
    """

    selected_ticket: Required[str]


class ListSelectedTicketUserResponse(StatusResponse):
    """获取选人ticket对应的用户的返回字段.

    Attributes:
        operator_open_user_id: 选人用户的open_userid。协议字段为 operator_open_userid。
        open_user_id_list: 此次选人操作中，在应用可见范围内的open_userid列表。协议字段为 open_userid_list。
        unauth_open_user_id_list: 此次选人操作中，不在应用可见范围内的open_userid列表。协议字段为 unauth_open_userid_list。
        total: 用户选择的总人数。
    """

    operator_open_user_id: JSONValue = Field(
        None, alias="operator_open_userid", description="选人用户的open_userid"
    )
    open_user_id_list: JSONValue = Field(
        None,
        alias="open_userid_list",
        description="此次选人操作中，在应用可见范围内的open_userid列表",
    )
    unauth_open_user_id_list: JSONValue = Field(
        None,
        alias="unauth_open_userid_list",
        description="此次选人操作中，不在应用可见范围内的open_userid列表",
    )
    total: JSONValue = Field(None, description="用户选择的总人数")


class SimpleListResponse(StatusResponse):
    """获取部门成员的返回字段.

    Attributes:
        user_list: 成员列表。协议字段为 userlist。
    """

    user_list: JSONValue = Field(None, alias="userlist", description="成员列表")


class TfaSuccBody(TypedDict, total=False):
    """使用二次验证的 JSON 业务字段.

    Attributes:
        user_id: 用户 ID。协议字段为 userid。
        tfa_code: 双重验证代码。
    """

    user_id: Required[Annotated[str, Field(alias="userid")]]
    tfa_code: Required[str]


class UpdateBody(TypedDict, total=False):
    """更新成员的 JSON 业务字段.

    Attributes:
        name: 名称。
        department: 部门。
        order: 顺序。
        position: 职位。
        mobile: 手机号。
        gender: 性别。
        email: 邮箱地址。
        biz_mail: 企业邮箱。
        biz_mail_alias: 企业邮箱别名。
        is_leader_in_dept: 是否为部门负责人。
        direct_leader: 直属上级。
        enable: 是否启用。
        avatar_media_id: 头像素材 ID。协议字段为 avatar_mediaid。
        telephone: 联系电话。
        alias: 别名。
        address: 地址。
        main_department: 主部门。
        ext_attr: 扩展属性。协议字段为 extattr。
        external_position: 对外职务。
        external_profile: 对外信息。
    """

    name: str
    department: list[int]
    order: list[int]
    position: Optional[str]
    mobile: Optional[str]
    gender: Optional[str]
    email: Optional[str]
    biz_mail: Optional[str]
    biz_mail_alias: JSONObject
    is_leader_in_dept: list[int]
    direct_leader: list[str]
    enable: Optional[int]
    avatar_media_id: Annotated[Optional[str], Field(alias="avatar_mediaid")]
    telephone: Optional[str]
    alias: Optional[str]
    address: Optional[str]
    main_department: Optional[int]
    ext_attr: Annotated[JSONObject, Field(alias="extattr")]
    external_position: Optional[str]
    external_profile: JSONObject


ConvertToOpenidResponse = ConvertToOpenIdResponse
ConvertToUseridResponse = ConvertToUserIdResponse
GetUseridByEmailBody = GetUserIdByEmailBody
GetUseridByEmailResponse = GetUserIdByEmailResponse
GetuseridBody = GetUserIdBody
GetuseridResponse = GetUserIdResponse
GetuserinfoResponse = GetUserInfoResponse
SimplelistResponse = SimpleListResponse


class BatchDeleteRequestBody(TypedDict):
    """批量删除成员的请求体.

    Attributes:
        user_id_list: 用户 ID 列表，最小长度为 1，最大长度为 200。协议字段为 useridlist。
    """

    user_id_list: Annotated[
        list[str], Field(alias="useridlist", min_length=1, max_length=200)
    ]


class ConvertToOpenIdRequestBody(TypedDict):
    """userid转openid的请求体.

    Attributes:
        user_id: 用户 ID，最小长度为 1。协议字段为 userid。
    """

    user_id: Annotated[str, Field(alias="userid", min_length=1)]


class ConvertToUserIdRequestBody(TypedDict):
    """openid转userid的请求体.

    Attributes:
        open_id: 用户 OpenID，最小长度为 1。协议字段为 openid。
    """

    open_id: Annotated[str, Field(alias="openid", min_length=1)]


class CreateRequestBody(CreateBody):
    """创建成员的请求体.

    Attributes:
        user_id: 用户 ID，最小长度为 1。协议字段为 userid。
        name: 名称，最小长度为 1。
    """

    user_id: Annotated[str, Field(alias="userid", min_length=1)]
    name: Annotated[str, Field(min_length=1)]


class UpdateRequestBody(UpdateBody):
    """更新成员的请求体.

    Attributes:
        user_id: 用户 ID，最小长度为 1。协议字段为 userid。
    """

    user_id: Annotated[str, Field(alias="userid", min_length=1)]
