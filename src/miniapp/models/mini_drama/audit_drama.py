"""小程序短剧审核的数据模型."""

from typing import Annotated, List, Optional

from pydantic import Field

from ....core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    JSONValue,
    RequestFields,
    RequestObject,
)
from ....core.models import StatusResponse as StatusResponse


class ReplaceMediaListFields(RequestFields, total=False):
    """需要替换的新旧媒体信息.

    Attributes:
        old: 原值。
        new: 新值。
    """

    old: Optional[JSONNumber]
    new: Optional[JSONNumber]


class DramaCopyright(RequestFields, total=False):
    """版权申报对象的字段.

    Attributes:
        proof_of_production: 生产证明，最大长度为 10。
        purchase_or_broadcast_authorization_certificate: 采购或直播授权证明，最大长度为 4。
    """

    proof_of_production: Optional[Annotated[list[str], Field(max_length=10)]]
    purchase_or_broadcast_authorization_certificate: Optional[
        Annotated[list[str], Field(max_length=4)]
    ]


class DramaActor(RequestFields, total=False):
    """短剧演员的姓名和角色.

    Attributes:
        name: 名称，最大长度为 30。
        role: 演员饰演的角色。
        profile: 个人资料，最大长度为 100。
    """

    name: Optional[Annotated[str, Field(max_length=30)]]
    role: Optional[Annotated[str, Field(max_length=30)]]
    profile: Optional[Annotated[str, Field(max_length=100)]]


class DramaCast(RequestFields, total=False):
    """短剧演职人员信息.

    Attributes:
        actor: 执行者，最小长度为 2，最大长度为 5。
    """

    actor: Optional[
        Annotated[list[RequestObject[DramaActor]], Field(min_length=2, max_length=5)]
    ]


class AuditDramaResponse(BaseResponse):
    """提交小程序短剧的剧目资料、剧集和资质材料供微信审核，支持首次提审和驳回后重新提审的响应数据.

    Attributes:
        drama_id: 剧目id。
    """

    drama_id: Optional[int] = Field(None, description="剧目id")


class GetDramaDramaInfoAuditDetail(BaseResponse):
    """审核状态的字段.

    Attributes:
        status: 审核状态：0 无效，1 审核中，2 最终失败，3 审核通过，4 驳回重填。
        audit_type: 审核事件通知中的类型：0 首次提审，1 再次提审，2 替换剧集，3 修改基本资料。
        create_time: 提审时间戳。
        audit_time: 审核时间戳。
    """

    status: Optional[int] = Field(
        None,
        description="审核状态：0 无效，1 审核中，2 最终失败，3 审核通过，4 驳回重填",
    )
    audit_type: Optional[int] = Field(
        None,
        description="审核事件通知中的类型：0 首次提审，1 再次提审，2 替换剧集，3 修改基本资料",
    )
    create_time: Optional[int] = Field(None, description="提审时间戳")
    audit_time: Optional[int] = Field(None, description="审核时间戳")


class GetDramaDramaInfoMediaList(BaseResponse):
    """剧集信息条目.

    Attributes:
        media_id: 媒资文件id。
    """

    media_id: Optional[int] = Field(None, description="媒资文件id")


class GetDramaDramaInfoActorListActor(BaseResponse):
    """演员条目.

    Attributes:
        name: 演员姓名，格式要求：可填写30个字符，支持输入中文、英文和·。
        photo_material_id: 演员照片临时material_id。
        role: 饰演的角色名，最多 30 个字符，可含中文、英文及指定标点。
        profile: 演员简介，填写内容可参考：生日、星座、籍贯、身高、毕业院校、历史/代表作品、获奖信息、成就等(以上要素需至少满足3项或涵盖任一要素且不少于20字）)。
    """

    name: Optional[str] = Field(
        None, description="演员姓名，格式要求：可填写30个字符，支持输入中文、英文和·"
    )
    photo_material_id: Optional[str] = Field(
        None, description="演员照片临时material_id"
    )
    role: Optional[str] = Field(
        None, description="饰演的角色名，最多 30 个字符，可含中文、英文及指定标点"
    )
    profile: Optional[str] = Field(
        None,
        description="演员简介，填写内容可参考：生日、星座、籍贯、身高、毕业院校、历史/代表作品、获奖信息、成就等(以上要素需至少满足3项或涵盖任一要素且不少于20字）",
    )


class GetDramaDramaInfoActorList(BaseResponse):
    """演员信息.

    Attributes:
        actor: 演员列表。
    """

    actor: Optional[list[GetDramaDramaInfoActorListActor]] = Field(
        None, description="演员列表"
    )


class GetDramaDramaInfo(BaseResponse):
    """剧目信息.

    Attributes:
        drama_id: 剧目id。
        create_time: 创建时间，时间戳。
        name: 剧名。
        cover_url: 剧目海报链接，根据提审时提交的cover_material_id转存得到。
        media_count: 剧集数目。
        producer: 制作方。
        playwright: 编剧。
        description: 剧目简介。
        production_license: 广播电视节目制作经营许可证。
        audit_detail: 审核状态。
        media_list: 剧集信息列表。
        expedited: 1表示审核加急，0或空为非加急审核。
        recommendations: 剧目推荐语。
        promotion_poster: 推广海报。
        actor_list: 演员信息。
        status: 剧目状态：0 正常可播，1 审核中，2 审核失败，3 平台下架。
        other_material: 其他材料。
    """

    drama_id: Optional[int] = Field(None, description="剧目id")
    create_time: Optional[int] = Field(None, description="创建时间，时间戳")
    name: Optional[str] = Field(None, description="剧名")
    cover_url: Optional[str] = Field(
        None, description="剧目海报链接，根据提审时提交的cover_material_id转存得到"
    )
    media_count: Optional[int] = Field(None, description="剧集数目")
    producer: Optional[str] = Field(None, description="制作方")
    playwright: Optional[str] = Field(None, description="编剧")
    description: Optional[str] = Field(None, description="剧目简介")
    production_license: Optional[str] = Field(
        None, description="广播电视节目制作经营许可证"
    )
    audit_detail: Optional[GetDramaDramaInfoAuditDetail] = Field(
        None, description="审核状态"
    )
    media_list: Optional[list[GetDramaDramaInfoMediaList]] = Field(
        None, description="剧集信息列表"
    )
    expedited: Optional[JSONNumber] = Field(
        None, description="1表示审核加急，0或空为非加急审核"
    )
    recommendations: Optional[str] = Field(None, description="剧目推荐语")
    promotion_poster: Optional[str] = Field(None, description="推广海报")
    actor_list: Optional[GetDramaDramaInfoActorList] = Field(
        None, description="演员信息"
    )
    status: Optional[int] = Field(
        None, description="剧目状态：0 正常可播，1 审核中，2 审核失败，3 平台下架"
    )
    other_material: Optional[str] = Field(None, description="其他材料")


class GetDramaResponse(BaseResponse):
    """按剧目 ID 查询已提交短剧的基本资料、各集媒资和首次提审或重新提审的审核记录的响应数据.

    Attributes:
        drama_info: 剧目信息。
    """

    drama_info: Optional[GetDramaDramaInfo] = Field(None, description="剧目信息")


class GetDramaLatestAuditInfoResponse(BaseResponse):
    """查询指定剧目在某一审核类型下最近一次提交的状态和时间的响应数据.

    Attributes:
        audit_detail: 该剧目在请求指定的 audit_type 下最近一次提审的状态和时间。
    """

    audit_detail: Optional[GetDramaDramaInfoAuditDetail] = Field(
        None,
        description="该剧目在请求指定的 audit_type 下最近一次提审的状态和时间",
    )


class ListDramasDramaInfoList(BaseResponse):
    """短剧列表中的剧目信息.

    Attributes:
        drama_id: 剧目id。
        create_time: 创建时间，时间戳。
        name: 剧名。
        cover_url: 剧目海报链接，根据提审时提交的cover_material_id转存得到。
        media_count: 剧集数目。
        producer: 制作方。
        playwright: 编剧。
        description: 剧目简介。
        production_license: 广播电视节目制作经营许可证。
        audit_detail: 审核状态。
        media_list: 剧集信息列表。
        expedited: 1表示审核加急，0或空为非加急审核。
        recommendations: 剧目推荐语。
        promotion_poster: 推广海报。
        actor_list: 演员信息。
        status: 剧目状态：0 正常可播，1 审核中，2 审核失败，3 平台下架。
    """

    drama_id: Optional[int] = Field(None, description="剧目id")
    create_time: Optional[int] = Field(None, description="创建时间，时间戳")
    name: Optional[str] = Field(None, description="剧名")
    cover_url: Optional[str] = Field(
        None, description="剧目海报链接，根据提审时提交的cover_material_id转存得到"
    )
    media_count: Optional[int] = Field(None, description="剧集数目")
    producer: Optional[str] = Field(None, description="制作方")
    playwright: Optional[str] = Field(None, description="编剧")
    description: Optional[str] = Field(None, description="剧目简介")
    production_license: Optional[str] = Field(
        None, description="广播电视节目制作经营许可证"
    )
    audit_detail: Optional[GetDramaDramaInfoAuditDetail] = Field(
        None, description="审核状态"
    )
    media_list: Optional[list[GetDramaDramaInfoMediaList]] = Field(
        None, description="剧集信息列表"
    )
    expedited: Optional[JSONNumber] = Field(
        None, description="1表示审核加急，0或空为非加急审核"
    )
    recommendations: Optional[str] = Field(None, description="剧目推荐语")
    promotion_poster: Optional[str] = Field(None, description="推广海报")
    actor_list: Optional[GetDramaDramaInfoActorList] = Field(
        None, description="演员信息"
    )
    status: Optional[int] = Field(
        None, description="剧目状态：0 正常可播，1 审核中，2 审核失败，3 平台下架"
    )


class ListDramasResponse(BaseResponse):
    """分页列出当前小程序已提交的短剧及其剧集、播放状态和审核信息的响应数据.

    Attributes:
        drama_info_list: 当前页的已提交剧目，每项包含剧目资料、剧集及审核信息。
    """

    drama_info_list: Optional[list[ListDramasDramaInfoList]] = Field(
        None, description="当前页的已提交剧目，每项包含剧目资料、剧集及审核信息"
    )


class AuditDramaRequest(BaseRequest):
    """提交小程序短剧的剧目资料、剧集和资质材料供微信审核，支持首次提审和驳回后重新提审的请求参数.

    Attributes:
        drama_id: 首次提审时省略。重新提审时传上一次返回的 drama_id，以更新同一剧目。
        name: 首次提审必填的剧名；重新提审时仅在改名时传入。
        media_count: 首次提审必填的总集数。重新提审可省略；填写时须与首次提交一致。
        media_id_list: 首次提审按剧集顺序传入全部视频媒资 ID，数量须等于 media_count。
        description: 剧目简介，最多 200 个字符。此 SDK 调用首次提审和重新提审均需传入 description 和 copyright。
        recommendations: 剧目推荐语，可填写30个字符。
        cover_material_id: 剧目封面的临时图片素材 ID，首次提审必填；重审时如需换图再提交。
        promotion_poster_material_id: 可选推广海报的临时图片素材 ID。
        producer: 制作方名称，首次提审必填；重审时如需更改再提交。
        authorized_material_id: 旧版权声明或播放授权材料的素材 ID，微信自 2026 年 7 月 28 日起弃用。
        qualification_type: 首次提审须指定资质类别。1 表示已有网络剧片发行许可证或重点节目备案号。
        registration_number: 资质类别为 1 时必填，填写与证明文件一致的许可证编号或备案号。
        qualification_certificate_material_id: 资质类别为 1 时必填，填写许可证图片或广电备案系统截图的临时素材 ID。
        cost_commitment_letter_material_id: 资质类别为 2 时必填，填写按微信现行模板上传的《成本配置比例情况报告》的素材 ID。
        cost_of_production: 资质类别为 2 时必填，以万元为单位填写 1 至 99 的整数，与成本报告金额一致。
        expedited: 首次提审填 1 申请加急，填 0 或省略为普通审核。每日有 5 次加急机会；重审沿用首次设置。
        actor_list: 真人剧（drama_type=2）必填，漫剧和数字真人剧可省略。传含 actor 键的对象。
        other_material_material_id: 补充审核材料的素材 ID。互动短剧需提交覆盖所有剧情分支的走线图。
        replace_media_list: 驳回后重审时替换未通过的剧集。逐集填写旧、新媒资 ID（均为 int），例如 ``[{"old": 20001, "new": 20021}]``。
        copyright: 版权申报对象，包含以下字段。
        drama_type: 首次提审须指定剧目类型：1 为漫剧，2 为真人剧，3 为数字真人剧。
        content_declared: 视频含 AI 生成内容时填 1，并提供 ai_software_ownership_proof_list；无此类内容填 0 或省略。
        ai_software_ownership_proof: 旧版单张 AI 制作证明截图的临时素材 ID。新提审请使用 ai_software_ownership_proof_list。
        other_platform_publication_proof: 已在其他平台上架时提供的发布证明，如作品管理页截图。列表元素为临时素材 ID 字符串，最多 4 个。
        ai_software_ownership_proof_list: 声明含 AI 内容时必填，列表元素为制作截图或视频的临时素材 ID 字符串，最多 3 个。
    """

    drama_id: Optional[int] = Field(
        None,
        description="首次提审时省略。重新提审时传上一次返回的 drama_id，以更新同一剧目。",
    )
    name: Optional[str] = Field(
        None, description="首次提审必填的剧名；重新提审时仅在改名时传入。"
    )
    media_count: Optional[int] = Field(
        None,
        description="首次提审必填的总集数。重新提审可省略；填写时须与首次提交一致。",
    )
    media_id_list: Optional[List[int]] = Field(
        None,
        description="首次提审按剧集顺序传入全部视频媒资 ID，数量须等于 media_count。",
    )
    description: str = Field(
        max_length=200,
        description="剧目简介，最多 200 个字符。此 SDK 调用首次提审和重新提审均需传入 description 和 copyright。",
    )
    recommendations: Optional[str] = Field(
        None, max_length=30, description="剧目推荐语，可填写30个字符。"
    )
    cover_material_id: Optional[str] = Field(
        None,
        description="剧目封面的临时图片素材 ID，首次提审必填；重审时如需换图再提交。",
    )
    promotion_poster_material_id: Optional[str] = Field(
        None, description="可选推广海报的临时图片素材 ID。"
    )
    producer: Optional[str] = Field(
        None, description="制作方名称，首次提审必填；重审时如需更改再提交。"
    )
    authorized_material_id: Optional[str] = Field(
        None,
        description="旧版权声明或播放授权材料的素材 ID，微信自 2026 年 7 月 28 日起弃用。",
    )
    qualification_type: Optional[int] = Field(
        None,
        description="首次提审须指定资质类别。1 表示已有网络剧片发行许可证或重点节目备案号；",
    )
    registration_number: Optional[str] = Field(
        None,
        description="资质类别为 1 时必填，填写与证明文件一致的许可证编号或备案号。",
    )
    qualification_certificate_material_id: Optional[str] = Field(
        None,
        description="资质类别为 1 时必填，填写许可证图片或广电备案系统截图的临时素材 ID。",
    )
    cost_commitment_letter_material_id: Optional[str] = Field(
        None,
        description="资质类别为 2 时必填，填写按微信现行模板上传的《成本配置比例情况报告》的素材 ID。",
    )
    cost_of_production: Optional[int] = Field(
        None,
        ge=1,
        le=99,
        description="资质类别为 2 时必填，以万元为单位填写 1 至 99 的整数，与成本报告金额一致。",
    )
    expedited: Optional[int] = Field(
        None,
        description="首次提审填 1 申请加急，填 0 或省略为普通审核。每日有 5 次加急机会；重审沿用首次设置。",
    )
    actor_list: Optional[RequestObject[DramaCast]] = Field(
        None,
        description="真人剧（drama_type=2）必填，漫剧和数字真人剧可省略。传含 actor 键的对象，",
    )
    other_material_material_id: Optional[str] = Field(
        None,
        description="补充审核材料的素材 ID。互动短剧需提交覆盖所有剧情分支的走线图。",
    )
    replace_media_list: Optional[List[RequestObject[ReplaceMediaListFields]]] = Field(
        None,
        description='驳回后重审时替换未通过的剧集。逐集填写旧、新媒资 ID（均为 int），例如 ``[{"old": 20001, "new": 20021}]``。',
    )
    copyright: RequestObject[DramaCopyright] = Field(
        description="版权申报对象，包含以下字段。"
    )
    drama_type: Optional[int] = Field(
        None,
        description="首次提审须指定剧目类型：1 为漫剧，2 为真人剧，3 为数字真人剧。",
    )
    content_declared: Optional[int] = Field(
        None,
        description="视频含 AI 生成内容时填 1，并提供 ai_software_ownership_proof_list；无此类内容填 0 或省略。",
    )
    ai_software_ownership_proof: Optional[str] = Field(
        None,
        description="旧版单张 AI 制作证明截图的临时素材 ID。新提审请使用 ai_software_ownership_proof_list。",
    )
    other_platform_publication_proof: Optional[List[JSONValue]] = Field(
        None,
        max_length=4,
        description="已在其他平台上架时提供的发布证明，如作品管理页截图。列表元素为临时素材 ID 字符串，最多 4 个。",
    )
    ai_software_ownership_proof_list: Optional[List[JSONValue]] = Field(
        None,
        max_length=3,
        description="声明含 AI 内容时必填，列表元素为制作截图或视频的临时素材 ID 字符串，最多 3 个。",
    )


class GetDramaRequest(BaseRequest):
    """按剧目 ID 查询已提交短剧的基本资料、各集媒资和首次提审或重新提审的审核记录的请求参数.

    Attributes:
        drama_id: 提审返回的剧目 ID，可从 auditdrama 的结果或 listdramas 的剧目条目取得。
    """

    drama_id: int = Field(
        description="提审返回的剧目 ID，可从 auditdrama 的结果或 listdramas 的剧目条目取得。"
    )


class GetDramaLatestAuditInfoRequest(BaseRequest):
    """查询指定剧目在某一审核类型下最近一次提交的状态和时间的请求参数.

    Attributes:
        drama_id: 需要查询的剧目 ID。
        audit_type: 0 查首次提审，1 查重新提审，2 查替换剧集，3 查修改剧目基本信息。
    """

    drama_id: int = Field(description="需要查询的剧目 ID。")
    audit_type: int = Field(
        description="0 查首次提审，1 查重新提审，2 查替换剧集，3 查修改剧目基本信息。"
    )


class ListDramasRequest(BaseRequest):
    """分页列出当前小程序已提交的短剧及其剧集、播放状态和审核信息的请求参数.

    Attributes:
        limit: 本页最多返回的剧目数，上限为 100。
        offset: 跳过的剧目数。例如 limit=10 时，第一页传 0，第二页传 10。
    """

    limit: Optional[int] = Field(
        None, le=100, description="本页最多返回的剧目数，上限为 100。"
    )
    offset: Optional[int] = Field(
        None, description="跳过的剧目数。例如 limit=10 时，第一页传 0，第二页传 10。"
    )


class ReplaceDramaMediaRequest(BaseRequest):
    """在换集审核通过后，将已过审剧目中指定的旧剧集正式替换为新剧集的请求参数.

    Attributes:
        drama_id: 已通过审核的目标剧目 ID。
        old_media_id: 该剧目中待替换的旧视频媒资 ID，与换集申请的 old 对应。
        new_media_id: 换集审核已通过的新视频媒资 ID，与换集申请的 new 对应。
    """

    drama_id: int = Field(description="已通过审核的目标剧目 ID。")
    old_media_id: int = Field(
        description="该剧目中待替换的旧视频媒资 ID，与换集申请的 old 对应。"
    )
    new_media_id: int = Field(
        description="换集审核已通过的新视频媒资 ID，与换集申请的 new 对应。"
    )


class SubmitModifyDramaBasicInfoReqRequest(BaseRequest):
    """为已过审的短剧提交基本资料变更申请，微信审核通过后更新资料的请求参数.

    Attributes:
        drama_id: 需要修改资料且已通过审核的剧目 ID。
        description: 剧目简介，支持填写200个字符。
        cover_material_id: 剧目海报临时material_id。
        recommendations: 剧目推荐语。
        promotion_poster_material_id: 推广海报临时material_id。
        alternate_name: 备用剧名。
        actor_list: 修改演员时传含 actor 键的对象，actor 数组须列出修改后的全部演员。每项均含四个字符串字段：name（姓名）、photo_material_id（照片临时素材 ID）。
        qualification_type: 资质类别。1 表示已有网络剧片发行许可证或重点节目备案号。
        registration_number: 资质类别为 1 时必填，填写与证明文件一致的许可证编号或备案号。
        qualification_certificate_material_id: 资质类别为 1 时必填，填写许可证图片或广电备案系统截图的临时素材 ID。
        cost_of_production: 资质类别为 2 时必填，以万元为单位填写 1 至 99 的整数，与成本报告金额一致。
        cost_commitment_letter_material_id: 资质类别为 2 时必填，填写按微信现行模板上传的《成本配置比例情况报告》的素材 ID。
        other_material_material_id: 补充审核材料的素材 ID。互动短剧需提交覆盖所有剧情分支的走线图。
        producer: 申请版权保护时必填的制作方名称。
        copyright: 版权保护申报对象。存量剧目原先未申请版权保护的，提交修改时也须补齐验证资料。
    """

    drama_id: int = Field(description="需要修改资料且已通过审核的剧目 ID。")
    description: Optional[str] = Field(
        None, max_length=200, description="剧目简介，支持填写200个字符。"
    )
    cover_material_id: Optional[str] = Field(
        None, description="剧目海报临时material_id。"
    )
    recommendations: Optional[str] = Field(None, description="剧目推荐语。")
    promotion_poster_material_id: Optional[str] = Field(
        None, description="推广海报临时material_id。"
    )
    alternate_name: Optional[str] = Field(None, description="备用剧名。")
    actor_list: Optional[RequestObject[DramaCast]] = Field(
        None,
        description="修改演员时传含 actor 键的对象，actor 数组须列出修改后的全部演员。每项均含四个字符串字段：name（姓名）、photo_material_id（照片临时素材 ID）、",
    )
    qualification_type: Optional[int] = Field(
        None, description="资质类别。1 表示已有网络剧片发行许可证或重点节目备案号；"
    )
    registration_number: Optional[str] = Field(
        None,
        description="资质类别为 1 时必填，填写与证明文件一致的许可证编号或备案号。",
    )
    qualification_certificate_material_id: Optional[str] = Field(
        None,
        description="资质类别为 1 时必填，填写许可证图片或广电备案系统截图的临时素材 ID。",
    )
    cost_of_production: Optional[int] = Field(
        None,
        ge=1,
        le=99,
        description="资质类别为 2 时必填，以万元为单位填写 1 至 99 的整数，与成本报告金额一致。",
    )
    cost_commitment_letter_material_id: Optional[str] = Field(
        None,
        description="资质类别为 2 时必填，填写按微信现行模板上传的《成本配置比例情况报告》的素材 ID。",
    )
    other_material_material_id: Optional[str] = Field(
        None,
        description="补充审核材料的素材 ID。互动短剧需提交覆盖所有剧情分支的走线图。",
    )
    producer: Optional[str] = Field(
        None, description="申请版权保护时必填的制作方名称。"
    )
    copyright: Optional[RequestObject[DramaCopyright]] = Field(
        None,
        description="版权保护申报对象。存量剧目原先未申请版权保护的，提交修改时也须补齐验证资料。",
    )


class SubmitReplaceMediasRequest(BaseRequest):
    """为已过审剧目提交一组新旧剧集的替换审核申请的请求参数.

    Attributes:
        drama_id: 需要换集且已通过审核的剧目 ID。
        replace_media_list: 逐集填写旧、新媒资 ID（均为 int），例如 ``[{"old": 20001, "new": 20021}]``。
    """

    drama_id: int = Field(description="需要换集且已通过审核的剧目 ID。")
    replace_media_list: List[RequestObject[ReplaceMediaListFields]] = Field(
        description='逐集填写旧、新媒资 ID（均为 int），例如 ``[{"old": 20001, "new": 20021}]``。'
    )
