# Generated from src/miniapp/api/mini_drama/audit_drama.py by tools/generate_aio_api.py.
from typing import Any, List, Optional

from ....core.request import JSON, renamed_keywords, validate_request
from ....core.responses import response_parser
from ...models.mini_drama.audit_drama import (
    AuditDramaRequest,
    AuditDramaResponse,
    GetDramaLatestAuditInfoRequest,
    GetDramaLatestAuditInfoResponse,
    GetDramaRequest,
    GetDramaResponse,
    ListDramasRequest,
    ListDramasResponse,
    ReplaceDramaMediaRequest,
    StatusResponse,
    SubmitModifyDramaBasicInfoReqRequest,
    SubmitReplaceMediasRequest,
)
from .._base import MiniAppAPI


class AuditDramaAPI(MiniAppAPI):
    @renamed_keywords(copyright="copyright_info")
    @validate_request
    async def audit_drama(
        self,
        description: str,
        copyright_info: JSON,
        *,
        drama_id: Optional[int] = None,
        name: Optional[str] = None,
        media_count: Optional[int] = None,
        media_id_list: Optional[List[int]] = None,
        cover_material_id: Optional[str] = None,
        producer: Optional[str] = None,
        qualification_type: Optional[int] = None,
        drama_type: Optional[int] = None,
        recommendations: Optional[str] = None,
        promotion_poster_material_id: Optional[str] = None,
        authorized_material_id: Optional[str] = None,
        registration_number: Optional[str] = None,
        qualification_certificate_material_id: Optional[str] = None,
        cost_commitment_letter_material_id: Optional[str] = None,
        cost_of_production: Optional[int] = None,
        expedited: Optional[int] = None,
        actor_list: Optional[JSON] = None,
        other_material_material_id: Optional[str] = None,
        replace_media_list: Optional[List[JSON]] = None,
        content_declared: Optional[int] = None,
        ai_software_ownership_proof: Optional[str] = None,
        other_platform_publication_proof: Optional[List[Any]] = None,
        ai_software_ownership_proof_list: Optional[List[Any]] = None,
    ) -> AuditDramaResponse:
        """接口英文名：auditDrama

        该接口用于提交小程序短剧的剧目资料、剧集和资质材料供微信审核，支持首次提审和驳回后重新提审。

        :param description: 剧目简介，最多 200 个字符。此 SDK 调用首次提审和重新提审均需传入 description 和 copyright_info。
        :type description: str
        :param copyright_info: 版权申报对象，包含以下字段。

            - copyright_role（int）：1 为制作方，2 为版权方或授权播出方。
            - apply_for_copyright_protection（int）：申请版权保护，现行规则固定为 1。
            - copyright_verification（str）：填 "1" 使用版权证明材料，填 "2" 使用版权授权关系。
            - proof_of_production（list[str]）：必填，最多 10 个制作证明材料的临时素材 ID。
              真人剧可提交制作合同、视听作品登记证书或至少两份主创聘用合同。
              漫剧和数字真人剧须提交至少四张不同剧集的后期制作展示图，并按官方清单补充一种权属或创作证明。
            - purchase_or_broadcast_authorization_certificate（list[str]）：版权采买或播出授权证明，
              最多 4 个临时素材 ID。按材料验证时由相应权利方提供，按授权关系验证时可省略。
        :type copyright_info: JSON
        :param drama_id: 首次提审时省略。重新提审时传上一次返回的 drama_id，以更新同一剧目。
        :type drama_id: Optional[int]
        :param name: 首次提审必填的剧名；重新提审时仅在改名时传入。
        :type name: Optional[str]
        :param media_count: 首次提审必填的总集数。重新提审可省略；填写时须与首次提交一致。
        :type media_count: Optional[int]
        :param media_id_list: 首次提审按剧集顺序传入全部视频媒资 ID，数量须等于 media_count。
            重审时如提交整表，须维持原集序；仅替换未通过剧集时可用 replace_media_list 指定。
        :type media_id_list: Optional[List[int]]
        :param cover_material_id: 剧目封面的临时图片素材 ID，首次提审必填；重审时如需换图再提交。
        :type cover_material_id: Optional[str]
        :param producer: 制作方名称，首次提审必填；重审时如需更改再提交。
        :type producer: Optional[str]
        :param qualification_type: 首次提审须指定资质类别。1 表示已有网络剧片发行许可证或重点节目备案号；
            2 表示尚未取得上述资质且制作成本低于 100 万元。
        :type qualification_type: Optional[int]
        :param drama_type: 首次提审须指定剧目类型：1 为漫剧，2 为真人剧，3 为数字真人剧。
        :type drama_type: Optional[int]
        :param recommendations: 剧目推荐语，可填写30个字符。
        :type recommendations: Optional[str]
        :param promotion_poster_material_id: 可选推广海报的临时图片素材 ID。
        :type promotion_poster_material_id: Optional[str]
        :param authorized_material_id: 旧版权声明或播放授权材料的素材 ID，微信自 2026 年 7 月 28 日起弃用。
        :type authorized_material_id: Optional[str]
        :param registration_number: 资质类别为 1 时必填，填写与证明文件一致的许可证编号或备案号。
        :type registration_number: Optional[str]
        :param qualification_certificate_material_id: 资质类别为 1 时必填，填写许可证图片或广电备案系统截图的临时素材 ID。
        :type qualification_certificate_material_id: Optional[str]
        :param cost_commitment_letter_material_id: 资质类别为 2 时必填，填写按微信现行模板上传的《成本配置比例情况报告》的素材 ID。
        :type cost_commitment_letter_material_id: Optional[str]
        :param cost_of_production: 资质类别为 2 时必填，以万元为单位填写 1 至 99 的整数，与成本报告金额一致。
        :type cost_of_production: Optional[int]
        :param expedited: 首次提审填 1 申请加急，填 0 或省略为普通审核。每日有 5 次加急机会；重审沿用首次设置。
        :type expedited: Optional[int]
        :param actor_list: 真人剧（drama_type=2）必填，漫剧和数字真人剧可省略。传含 actor 键的对象，
            actor 是 2 至 5 个演员对象组成的列表。每项均含四个字符串字段：name（姓名）、photo_material_id（照片临时素材 ID）、
            role（饰演角色）、profile（演员简介）。
            姓名和角色各最多 30 个字符，简介最多 100 个字符。
        :type actor_list: Optional[JSON]
        :param other_material_material_id: 补充审核材料的素材 ID。互动短剧需提交覆盖所有剧情分支的走线图。
        :type other_material_material_id: Optional[str]
        :param replace_media_list: 驳回后重审时替换未通过的剧集。逐集填写旧、新媒资 ID（均为 int），例如 ``[{"old": 20001, "new": 20021}]``。
        :type replace_media_list: Optional[List[JSON]]
        :param content_declared: 视频含 AI 生成内容时填 1，并提供 ai_software_ownership_proof_list；无此类内容填 0 或省略。
        :type content_declared: Optional[int]
        :param ai_software_ownership_proof: 旧版单张 AI 制作证明截图的临时素材 ID。新提审请使用 ai_software_ownership_proof_list。
        :type ai_software_ownership_proof: Optional[str]
        :param other_platform_publication_proof: 已在其他平台上架时提供的发布证明，如作品管理页截图。列表元素为临时素材 ID 字符串，最多 4 个。
        :type other_platform_publication_proof: Optional[List[Any]]
        :param ai_software_ownership_proof_list: 声明含 AI 内容时必填，列表元素为制作截图或视频的临时素材 ID 字符串，最多 3 个。
            截图展示工具操作台、分镜、剧集和资产列表；视频还须展示不同集和分镜的提示词及片段。
        :type ai_software_ownership_proof_list: Optional[List[Any]]
        :returns: AuditDramaResponse 对象，包含剧目 ID。
            drama_id（Optional[int]）是本次提交的剧目 ID，可用于重新提审或查询审核进度。
        :rtype: AuditDramaResponse

        图片等临时素材须由提审的小程序账号上传。图片参数使用上传临时素材得到的 ID，
        media_id_list 和 replace_media_list 使用各集的视频媒资 ID。

        例如，首次提审返回剧目 ID 后，重审时可沿用原简介和版权材料，只替换被驳回的一集::

            from wechat_sdk_python.miniapp.api.mini_drama.audit_drama import AuditDramaAPI

            changes = {
                "description": description,
                "copyright_info": copyright_info,
                "drama_id": first_result.drama_id,
                "replace_media_list": [{"old": 20001, "new": 20021}],
            }
            result = AuditDramaAPI(client).audit_drama(**changes)

        在异步函数内用同一组参数重审::

            from wechat_sdk_python.miniapp.aio_api.mini_drama.audit_drama import AuditDramaAPI

            result = await AuditDramaAPI(client).audit_drama(**changes)

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/auditdrama/api_auditdrama.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/auditdrama/api_auditdrama.md
        """
        return await self._arequest(
            "POST",
            "/wxa/sec/vod/auditdrama",
            json=AuditDramaRequest(
                drama_id=drama_id,
                name=name,
                media_count=media_count,
                media_id_list=media_id_list,
                description=description,
                recommendations=recommendations,
                cover_material_id=cover_material_id,
                promotion_poster_material_id=promotion_poster_material_id,
                producer=producer,
                authorized_material_id=authorized_material_id,
                qualification_type=qualification_type,
                registration_number=registration_number,
                qualification_certificate_material_id=qualification_certificate_material_id,
                cost_commitment_letter_material_id=cost_commitment_letter_material_id,
                cost_of_production=cost_of_production,
                expedited=expedited,
                actor_list=actor_list,
                other_material_material_id=other_material_material_id,
                replace_media_list=replace_media_list,
                copyright=copyright_info,
                drama_type=drama_type,
                content_declared=content_declared,
                ai_software_ownership_proof=ai_software_ownership_proof,
                other_platform_publication_proof=other_platform_publication_proof,
                ai_software_ownership_proof_list=ai_software_ownership_proof_list,
            ).to_payload(),
            result_processor=response_parser(AuditDramaResponse),
        )

    @validate_request
    async def get_drama(self, drama_id: int) -> GetDramaResponse:
        """接口英文名：getDrama

        该接口用于按剧目 ID 查询已提交短剧的基本资料、各集媒资和首次提审或重新提审的审核记录。

        :param drama_id: 提审返回的剧目 ID，可从 auditdrama 的结果或 listdramas 的剧目条目取得。
        :type drama_id: int
        :returns: GetDramaResponse 对象。drama_info（Optional[GetDramaDramaInfo]）有值时可读以下属性。

            - status（Optional[int]）：0 正常可播，1 审核中，2 审核失败，3 平台下架。
            - media_list（Optional[list[GetDramaDramaInfoMediaList]]）：各集记录，media_id（Optional[int]）为视频媒资 ID。
            - audit_detail（Optional[GetDramaDramaInfoAuditDetail]）：首次提审或重审的记录；
              status（Optional[int]）为 0 无效、1 审核中、2 最终失败、3 通过、4 驳回重填。
            - actor_list（Optional[GetDramaDramaInfoActorList]）：其中的 actor 列表含演员姓名、照片素材 ID、角色和简介。

            返回的图片链接为临时链接。审核失败或被驳回时，可按各集 media_id 查询媒资详情中的原因和截图。
        :rtype: GetDramaResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/auditdrama/api_getdrama.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/auditdrama/api_getdrama.md
        """
        return await self._arequest(
            "POST",
            "/wxa/sec/vod/getdrama",
            json=GetDramaRequest(drama_id=drama_id).to_payload(),
            result_processor=response_parser(GetDramaResponse),
        )

    @validate_request
    async def get_drama_latest_audit_info(
        self, drama_id: int, audit_type: int
    ) -> GetDramaLatestAuditInfoResponse:
        """接口英文名：getDramaLatestAuditInfo

        该接口用于查询指定剧目在某一审核类型下最近一次提交的状态和时间。

        :param drama_id: 需要查询的剧目 ID。
        :type drama_id: int
        :param audit_type: 0 查首次提审，1 查重新提审，2 查替换剧集，3 查修改剧目基本信息。
        :type audit_type: int
        :returns: GetDramaLatestAuditInfoResponse 对象。audit_detail（Optional[GetDramaDramaInfoAuditDetail]）有值时，
            status（Optional[int]）为 0 无效、1 审核中、2 最终失败、3 通过、4 驳回重填。
            create_time 和 audit_time（均为 Optional[int]）分别为提审和审核时间戳。
            audit_type 是事件通知字段，查询结果可省略。
        :rtype: GetDramaLatestAuditInfoResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/auditdrama/api_getdramalatestauditinfo.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/auditdrama/api_getdramalatestauditinfo.md
        """
        return await self._arequest(
            "POST",
            "/wxa/sec/vod/getdramalatestauditinfo",
            json=GetDramaLatestAuditInfoRequest(
                drama_id=drama_id, audit_type=audit_type
            ).to_payload(),
            result_processor=response_parser(GetDramaLatestAuditInfoResponse),
        )

    @validate_request
    async def list_dramas(
        self,
        *,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
    ) -> ListDramasResponse:
        """接口英文名：listDramas

        该接口用于分页列出当前小程序已提交的短剧及其剧集、播放状态和审核信息。

        :param limit: 本页最多返回的剧目数，上限为 100。
        :type limit: Optional[int]
        :param offset: 跳过的剧目数。例如 limit=10 时，第一页传 0，第二页传 10。
        :type offset: Optional[int]
        :returns: ListDramasResponse 对象。drama_info_list（Optional[list[ListDramasDramaInfoList]]）为本页的剧目列表。
            每项的 drama_id（Optional[int]）标识整部剧，media_list 中各项的 media_id（Optional[int]）标识单集视频。
            status（Optional[int]）为剧目状态，audit_detail.status（Optional[int]）为审核状态。
            返回的海报链接仅供临时使用。
        :rtype: ListDramasResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/auditdrama/api_listdramas.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/auditdrama/api_listdramas.md
        """
        return await self._arequest(
            "POST",
            "/wxa/sec/vod/listdramas",
            json=ListDramasRequest(limit=limit, offset=offset).to_payload(),
            result_processor=response_parser(ListDramasResponse),
        )

    @validate_request
    async def replace_drama_media(
        self, drama_id: int, old_media_id: int, new_media_id: int
    ) -> StatusResponse:
        """接口英文名：replaceDramaMedia

        该接口用于在换集审核通过后，将已过审剧目中指定的旧剧集正式替换为新剧集。

        :param drama_id: 已通过审核的目标剧目 ID。
        :type drama_id: int
        :param old_media_id: 该剧目中待替换的旧视频媒资 ID，与换集申请的 old 对应。
        :type old_media_id: int
        :param new_media_id: 换集审核已通过的新视频媒资 ID，与换集申请的 new 对应。
        :type new_media_id: int
        :returns: StatusResponse 对象。errcode（Optional[Union[int, str]]）为 0 表示成功，errmsg（Optional[str]）为状态说明。
            替换成功后使用 new_media_id 获取播放链接。旧 ID 在替换后 7 天内仍可获取播放链接。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/auditdrama/api_replacedramamedia.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/auditdrama/api_replacedramamedia.md
        """
        return await self._arequest(
            "POST",
            "/wxa/sec/vod/replacedramamedia",
            json=ReplaceDramaMediaRequest(
                drama_id=drama_id, old_media_id=old_media_id, new_media_id=new_media_id
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(copyright="copyright_info")
    @validate_request
    async def submit_modify_drama_basic_info_req(
        self,
        drama_id: int,
        *,
        description: Optional[str] = None,
        cover_material_id: Optional[str] = None,
        recommendations: Optional[str] = None,
        promotion_poster_material_id: Optional[str] = None,
        alternate_name: Optional[str] = None,
        actor_list: Optional[JSON] = None,
        qualification_type: Optional[int] = None,
        registration_number: Optional[str] = None,
        qualification_certificate_material_id: Optional[str] = None,
        cost_of_production: Optional[int] = None,
        cost_commitment_letter_material_id: Optional[str] = None,
        other_material_material_id: Optional[str] = None,
        producer: Optional[str] = None,
        copyright_info: Optional[JSON] = None,
    ) -> StatusResponse:
        """接口英文名：submitModifyDramaBasicInfoReq

        该接口用于为已过审的短剧提交基本资料变更申请，微信审核通过后更新资料。

        :param drama_id: 需要修改资料且已通过审核的剧目 ID。
        :type drama_id: int
        :param description: 剧目简介，支持填写200个字符。
        :type description: Optional[str]
        :param cover_material_id: 剧目海报临时material_id。
        :type cover_material_id: Optional[str]
        :param recommendations: 剧目推荐语。
        :type recommendations: Optional[str]
        :param promotion_poster_material_id: 推广海报临时material_id。
        :type promotion_poster_material_id: Optional[str]
        :param alternate_name: 备用剧名。
        :type alternate_name: Optional[str]
        :param actor_list: 修改演员时传含 actor 键的对象，actor 数组须列出修改后的全部演员。每项均含四个字符串字段：name（姓名）、photo_material_id（照片临时素材 ID）、
            role（饰演角色）、profile（演员简介）。
        :type actor_list: Optional[JSON]
        :param qualification_type: 资质类别。1 表示已有网络剧片发行许可证或重点节目备案号；
            2 表示尚未取得上述资质并按成本报告申请平台备案。
            微信允许 2024 年 5 月 27 日前发起提审的剧目修改一次资质类别。
        :type qualification_type: Optional[int]
        :param registration_number: 资质类别为 1 时必填，填写与证明文件一致的许可证编号或备案号。
        :type registration_number: Optional[str]
        :param qualification_certificate_material_id: 资质类别为 1 时必填，填写许可证图片或广电备案系统截图的临时素材 ID。
        :type qualification_certificate_material_id: Optional[str]
        :param cost_of_production: 资质类别为 2 时必填，以万元为单位填写 1 至 99 的整数，与成本报告金额一致。
        :type cost_of_production: Optional[int]
        :param cost_commitment_letter_material_id: 资质类别为 2 时必填，填写按微信现行模板上传的《成本配置比例情况报告》的素材 ID。
        :type cost_commitment_letter_material_id: Optional[str]
        :param other_material_material_id: 补充审核材料的素材 ID。互动短剧需提交覆盖所有剧情分支的走线图。
        :type other_material_material_id: Optional[str]
        :param producer: 申请版权保护时必填的制作方名称。
        :type producer: Optional[str]
        :param copyright_info: 版权保护申报对象。存量剧目原先未申请版权保护的，提交修改时也须补齐验证资料。
            copyright_role（int）填 1 表示制作方、2 表示授权播出方或版权方；
            apply_for_copyright_protection（int）填 1；copyright_verification（str）填 "1" 按材料或 "2" 按授权关系验证。
            proof_of_production（list[str]）传制作证明的临时素材 ID，最多 10 个；
            purchase_or_broadcast_authorization_certificate（list[str]）可传最多 4 个采买或播出授权证明的临时素材 ID。
        :type copyright_info: Optional[JSON]
        :returns: StatusResponse 对象。errcode（Optional[Union[int, str]]）为 0 表示成功，errmsg（Optional[str]）为状态说明。
            成功表示修改申请已受理。可等候审核通知，或用 getdramalatestauditinfo 查询 audit_type=3 的结果。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/auditdrama/api_submitmodifydramabasicinforeq.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/auditdrama/api_submitmodifydramabasicinforeq.md
        """
        return await self._arequest(
            "POST",
            "/wxa/sec/vod/modifydramabasicinfo",
            json=SubmitModifyDramaBasicInfoReqRequest(
                drama_id=drama_id,
                description=description,
                cover_material_id=cover_material_id,
                recommendations=recommendations,
                promotion_poster_material_id=promotion_poster_material_id,
                alternate_name=alternate_name,
                actor_list=actor_list,
                qualification_type=qualification_type,
                registration_number=registration_number,
                qualification_certificate_material_id=qualification_certificate_material_id,
                cost_of_production=cost_of_production,
                cost_commitment_letter_material_id=cost_commitment_letter_material_id,
                other_material_material_id=other_material_material_id,
                producer=producer,
                copyright=copyright_info,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def submit_replace_medias(
        self, drama_id: int, replace_media_list: List[JSON]
    ) -> StatusResponse:
        """接口英文名：submitReplaceMedias

        该接口用于为已过审剧目提交一组新旧剧集的替换审核申请。

        :param drama_id: 需要换集且已通过审核的剧目 ID。
        :type drama_id: int
        :param replace_media_list: 逐集填写旧、新媒资 ID（均为 int），例如 ``[{"old": 20001, "new": 20021}]``。
        :type replace_media_list: List[JSON]
        :returns: StatusResponse 对象。errcode（Optional[Union[int, str]]）为 0 表示成功，errmsg（Optional[str]）为状态说明。
            成功表示申请已受理。收到通过通知或查到 audit_type=2 的审核通过结果后，
            须在通过之日起 7 天内调用 replacedramamedia 正式替换对应剧集。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/auditdrama/api_submitreplacemedias.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/auditdrama/api_submitreplacemedias.md
        """
        return await self._arequest(
            "POST",
            "/wxa/sec/vod/submitreplacedramamedias",
            json=SubmitReplaceMediasRequest(
                drama_id=drama_id, replace_media_list=replace_media_list
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
