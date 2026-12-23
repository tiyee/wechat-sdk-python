"""企业微信应用被动回复的内容模型和 XML 封装."""

from typing import Literal, Optional, Union

from pydantic import Field, model_validator
from typing_extensions import Annotated, Self

from ...core.models import BaseRequest, BinaryFlag, IntOption, max_utf8_bytes
from ..exceptions import CallbackFormatError
from ._base import AppMessage, Nonempty
from ._codec import xml_bytes

Title = Annotated[str, max_utf8_bytes(128)]
Description = Annotated[str, max_utf8_bytes(512)]
Key = Annotated[Nonempty, max_utf8_bytes(1024)]


class _ReplyPart(BaseRequest):
    """保护回复内容，避免异常上下文打印模型时包含消息原文."""

    def __repr_args__(self):
        """将模型的字符串表示限制为类型名称.

        Returns:
            空字段序列。
        """
        return ()


class TextReply(_ReplyPart):
    """文本回复.

    Attributes:
        content: 正文，不超过 2048 字节。
    """

    content: Annotated[Nonempty, max_utf8_bytes(2048)] = Field(
        validation_alias="Content",
        serialization_alias="Content",
        description="正文，不超过 2048 字节。",
    )


class ImageReply(_ReplyPart):
    """图片回复.

    Attributes:
        media_id: 图片素材 MediaId。
    """

    media_id: Nonempty = Field(
        validation_alias="MediaId",
        serialization_alias="MediaId",
        description="图片素材 MediaId。",
    )


class VoiceReply(_ReplyPart):
    """语音回复.

    Attributes:
        media_id: 语音素材 MediaId。
    """

    media_id: Nonempty = Field(
        validation_alias="MediaId",
        serialization_alias="MediaId",
        description="语音素材 MediaId。",
    )


class VideoReply(_ReplyPart):
    """视频回复.

    Attributes:
        media_id: 视频素材 MediaId。
        title: Title，最多 128 字节。
        description: Description，最多 512 字节。
    """

    media_id: Nonempty = Field(
        validation_alias="MediaId",
        serialization_alias="MediaId",
        description="视频素材 MediaId。",
    )
    title: Optional[Title] = Field(
        None,
        validation_alias="Title",
        serialization_alias="Title",
        description="Title，最多 128 字节。",
    )
    description: Optional[Description] = Field(
        None,
        validation_alias="Description",
        serialization_alias="Description",
        description="Description，最多 512 字节。",
    )


class Article(_ReplyPart):
    """被动回复图文条目.

    Attributes:
        title: Title，最多 128 字节。
        description: Description，最多 512 字节。
        url: Url，跳转链接。
        pic_url: PicUrl，封面图片地址。
    """

    title: Title = Field(
        validation_alias="Title",
        serialization_alias="Title",
        min_length=1,
        description="Title，最多 128 字节。",
    )
    description: Optional[Description] = Field(
        None,
        validation_alias="Description",
        serialization_alias="Description",
        description="Description，最多 512 字节。",
    )
    url: Nonempty = Field(
        validation_alias="Url", serialization_alias="Url", description="Url，跳转链接。"
    )
    pic_url: Optional[str] = Field(
        None,
        validation_alias="PicUrl",
        serialization_alias="PicUrl",
        description="PicUrl，封面图片地址。",
    )


class NewsReply(_ReplyPart):
    """图文回复.

    Attributes:
        articles: Articles 下的有序图文列表。
    """

    articles: list[Article] = Field(
        validation_alias="Articles",
        serialization_alias="Articles",
        min_length=1,
        description="Articles 下的有序图文列表。",
    )


class UpdateButtonReply(_ReplyPart):
    """替换已点击按钮的文字.

    Attributes:
        replace_name: ReplaceName，替换后的文案。
    """

    replace_name: Nonempty = Field(
        validation_alias="ReplaceName",
        serialization_alias="ReplaceName",
        description="ReplaceName，替换后的文案。",
    )


class CardAction(_ReplyPart):
    """卡片点击后的跳转.

    Attributes:
        type_: Type，0 表示不跳转，1 为网页，2 为小程序。
        url: Url，网页地址。
        app_id: AppId，小程序标识。
        page_path: PagePath，小程序页面。
    """

    type_: IntOption[Literal[0, 1, 2]] = Field(
        0,
        validation_alias="Type",
        serialization_alias="Type",
        description="Type，0 表示不跳转，1 为网页，2 为小程序。",
    )
    url: Optional[Nonempty] = Field(
        None,
        validation_alias="Url",
        serialization_alias="Url",
        description="Url，网页地址。",
    )
    app_id: Optional[Nonempty] = Field(
        None,
        validation_alias="AppId",
        serialization_alias="AppId",
        description="AppId，小程序标识。",
    )
    page_path: Optional[str] = Field(
        None,
        validation_alias="PagePath",
        serialization_alias="PagePath",
        description="PagePath，小程序页面。",
    )

    @model_validator(mode="after")
    def _destination(self) -> Self:
        """检查跳转类型对应的必填字段.

        Returns:
            Self: 已验证的跳转。
        """
        if (self.type_ == 1 and not self.url) or (self.type_ == 2 and not self.app_id):
            raise ValueError("Missing card destination")
        return self


class CardButton(_ReplyPart):
    """卡片操作按钮.

    Attributes:
        text: Text，按钮文案。
        key: Key，操作标识，最多 1024 字节。
        style: Style，按钮样式。
    """

    text: Nonempty = Field(
        validation_alias="Text",
        serialization_alias="Text",
        description="Text，按钮文案。",
    )
    key: Key = Field(
        validation_alias="Key",
        serialization_alias="Key",
        description="Key，操作标识，最多 1024 字节。",
    )
    style: Optional[IntOption[Literal[1, 2, 3, 4]]] = Field(
        None,
        validation_alias="Style",
        serialization_alias="Style",
        description="Style，按钮样式。",
    )


class CardSource(_ReplyPart):
    """卡片来源.

    Attributes:
        icon_url: IconUrl，来源图标。
        desc: Desc，描述。
        desc_color: DescColor，来源文字颜色，0 至 3。
    """

    icon_url: Optional[str] = Field(
        None,
        validation_alias="IconUrl",
        serialization_alias="IconUrl",
        description="IconUrl，来源图标。",
    )
    desc: Optional[str] = Field(
        None,
        validation_alias="Desc",
        serialization_alias="Desc",
        description="Desc，描述。",
    )
    desc_color: Optional[IntOption[Literal[0, 1, 2, 3]]] = Field(
        None,
        validation_alias="DescColor",
        serialization_alias="DescColor",
        description="DescColor，来源文字颜色，0 至 3。",
    )


class CardTitle(_ReplyPart):
    """卡片标题、突出内容或纵向条目.

    Attributes:
        title: Title，标题。
        desc: Desc，描述。
    """

    title: Optional[str] = Field(
        None,
        validation_alias="Title",
        serialization_alias="Title",
        description="Title，标题。",
    )
    desc: Optional[str] = Field(
        None,
        validation_alias="Desc",
        serialization_alias="Desc",
        description="Desc，描述。",
    )


class CardImage(_ReplyPart):
    """图文卡片封面.

    Attributes:
        url: Url，图片地址。
        aspect_ratio: AspectRatio，宽高比，在 1.3 和 2.25 之间。
    """

    url: Nonempty = Field(
        validation_alias="Url", serialization_alias="Url", description="Url，图片地址。"
    )
    aspect_ratio: Optional[float] = Field(
        None,
        validation_alias="AspectRatio",
        serialization_alias="AspectRatio",
        gt=1.3,
        lt=2.25,
        description="AspectRatio，宽高比，在 1.3 和 2.25 之间。",
    )


class CardJump(CardAction):
    """卡片跳转链接.

    Attributes:
        title: Title，跳转文案。
    """

    title: Nonempty = Field(
        validation_alias="Title",
        serialization_alias="Title",
        description="Title，跳转文案。",
    )


class QuoteArea(CardAction):
    """引用区域.

    Attributes:
        app_id: Appid，小程序标识，按区域协议保留小写 id。
        title: Title，标题。
        quote_text: QuoteText，引用内容。
    """

    app_id: Optional[Nonempty] = Field(
        None,
        validation_alias="Appid",
        serialization_alias="Appid",
        description="Appid，小程序标识，按区域协议保留小写 id。",
    )
    title: Optional[str] = Field(
        None,
        validation_alias="Title",
        serialization_alias="Title",
        description="Title，标题。",
    )
    quote_text: Optional[str] = Field(
        None,
        validation_alias="QuoteText",
        serialization_alias="QuoteText",
        description="QuoteText，引用内容。",
    )


class ImageTextArea(CardAction):
    """左图右文区域.

    Attributes:
        app_id: Appid，小程序标识，按区域协议保留小写 id。
        title: Title，标题。
        desc: Desc，描述。
        image_url: ImageUrl，图片地址。
    """

    app_id: Optional[Nonempty] = Field(
        None,
        validation_alias="Appid",
        serialization_alias="Appid",
        description="Appid，小程序标识，按区域协议保留小写 id。",
    )
    title: Optional[str] = Field(
        None,
        validation_alias="Title",
        serialization_alias="Title",
        description="Title，标题。",
    )
    desc: Optional[str] = Field(
        None,
        validation_alias="Desc",
        serialization_alias="Desc",
        description="Desc，描述。",
    )
    image_url: Nonempty = Field(
        validation_alias="ImageUrl",
        serialization_alias="ImageUrl",
        description="ImageUrl，图片地址。",
    )


class HorizontalContent(_ReplyPart):
    """卡片的横向条目.

    Attributes:
        key_name: KeyName，二级标题。
        value: Value，二级内容或文件名。
        type_: Type，0 为文本，1 为链接，2 为附件，3 为成员。
        url: Url，网页地址。
        media_id: MediaId，附件标识。
        user_id: UserId，成员标识。
    """

    key_name: Nonempty = Field(
        validation_alias="KeyName",
        serialization_alias="KeyName",
        description="KeyName，二级标题。",
    )
    value: Optional[str] = Field(
        None,
        validation_alias="Value",
        serialization_alias="Value",
        description="Value，二级内容或文件名。",
    )
    type_: Optional[IntOption[Literal[0, 1, 2, 3]]] = Field(
        None,
        validation_alias="Type",
        serialization_alias="Type",
        description="Type，0 为文本，1 为链接，2 为附件，3 为成员。",
    )
    url: Optional[Nonempty] = Field(
        None,
        validation_alias="Url",
        serialization_alias="Url",
        description="Url，网页地址。",
    )
    media_id: Optional[Nonempty] = Field(
        None,
        validation_alias="MediaId",
        serialization_alias="MediaId",
        description="MediaId，附件标识。",
    )
    user_id: Optional[Nonempty] = Field(
        None,
        validation_alias="UserId",
        serialization_alias="UserId",
        description="UserId，成员标识。",
    )

    @model_validator(mode="after")
    def _target(self) -> Self:
        """核对横向条目的链接、附件与成员标识.

        Returns:
            Self: 含对应跳转目标的条目。
        """
        targets = {1: self.url, 2: self.media_id, 3: self.user_id}
        if self.type_ and not targets[self.type_]:
            raise ValueError("Missing horizontal content target")
        return self


class CardOption(_ReplyPart):
    """选择器选项.

    Attributes:
        id: Id，选项标识，最多 128 字节。
        text: Text，选项文案。
    """

    id: Annotated[Nonempty, max_utf8_bytes(128)] = Field(
        validation_alias="Id",
        serialization_alias="Id",
        description="Id，选项标识，最多 128 字节。",
    )
    text: Nonempty = Field(
        validation_alias="Text",
        serialization_alias="Text",
        description="Text，选项文案。",
    )


class VoteOption(CardOption):
    """投票选项.

    Attributes:
        is_checked: IsChecked，是否默认选中。
    """

    is_checked: Optional[bool] = Field(
        None,
        validation_alias="IsChecked",
        serialization_alias="IsChecked",
        description="IsChecked，是否默认选中。",
    )


class CardSelection(_ReplyPart):
    """下拉选择器.

    Attributes:
        question_key: QuestionKey，问题标识，最多 1024 字节。
        title: Title，标题。
        selected_id: SelectedId，默认选中项。
        option_list: OptionList，一至十个选项。
        disable: Disable，是否禁用选择。
    """

    question_key: Key = Field(
        validation_alias="QuestionKey",
        serialization_alias="QuestionKey",
        description="QuestionKey，问题标识，最多 1024 字节。",
    )
    title: Optional[str] = Field(
        None,
        validation_alias="Title",
        serialization_alias="Title",
        description="Title，标题。",
    )
    selected_id: Optional[str] = Field(
        None,
        validation_alias="SelectedId",
        serialization_alias="SelectedId",
        description="SelectedId，默认选中项。",
    )
    option_list: list[CardOption] = Field(
        validation_alias="OptionList",
        serialization_alias="OptionList",
        min_length=1,
        max_length=10,
        description="OptionList，一至十个选项。",
    )
    disable: Optional[bool] = Field(
        None,
        validation_alias="Disable",
        serialization_alias="Disable",
        description="Disable，是否禁用选择。",
    )


class CheckBox(_ReplyPart):
    """投票题目.

    Attributes:
        question_key: QuestionKey，问题标识，最多 1024 字节。
        mode: Mode，0 为单选，1 为多选。
        option_list: OptionList，一至二十个选项。
        disable: Disable，是否禁用选择。
    """

    question_key: Key = Field(
        validation_alias="QuestionKey",
        serialization_alias="QuestionKey",
        description="QuestionKey，问题标识，最多 1024 字节。",
    )
    mode: Optional[BinaryFlag] = Field(
        None,
        validation_alias="Mode",
        serialization_alias="Mode",
        description="Mode，0 为单选，1 为多选。",
    )
    option_list: list[VoteOption] = Field(
        validation_alias="OptionList",
        serialization_alias="OptionList",
        min_length=1,
        max_length=20,
        description="OptionList，一至二十个选项。",
    )
    disable: Optional[bool] = Field(
        None,
        validation_alias="Disable",
        serialization_alias="Disable",
        description="Disable，是否禁用选择。",
    )


class SubmitButton(_ReplyPart):
    """提交按钮.

    Attributes:
        key: Key，提交标识，最多 1024 字节。
        text: Text，按钮文案，可省略。
    """

    key: Key = Field(
        validation_alias="Key",
        serialization_alias="Key",
        description="Key，提交标识，最多 1024 字节。",
    )
    text: Optional[str] = Field(
        None,
        validation_alias="Text",
        serialization_alias="Text",
        description="Text，按钮文案，可省略。",
    )


class CardMenuAction(_ReplyPart):
    """右上角菜单操作.

    Attributes:
        key: Key，操作标识，最多 1024 字节。
        text: Text，操作文案。
    """

    key: Key = Field(
        validation_alias="Key",
        serialization_alias="Key",
        description="Key，操作标识，最多 1024 字节。",
    )
    text: Nonempty = Field(
        validation_alias="Text",
        serialization_alias="Text",
        description="Text，操作文案。",
    )


class ActionMenu(_ReplyPart):
    """卡片操作菜单.

    Attributes:
        desc: Desc，描述。
        action_list: ActionList，一至十个操作。
    """

    desc: Optional[str] = Field(
        None,
        validation_alias="Desc",
        serialization_alias="Desc",
        description="Desc，描述。",
    )
    action_list: list[CardMenuAction] = Field(
        validation_alias="ActionList",
        serialization_alias="ActionList",
        min_length=1,
        max_length=10,
        description="ActionList，一至十个操作。",
    )

    @model_validator(mode="after")
    def _unique_keys(self) -> Self:
        """核对同一张卡片的菜单操作标识.

        Returns:
            Self: 具有唯一操作标识的菜单。
        """
        if len({item.key for item in self.action_list}) != len(self.action_list):
            raise ValueError("Duplicate action key")
        return self


class TemplateCard(_ReplyPart):
    """整卡更新的公共内容.

    Attributes:
        main_title: MainTitle，标题和副标题。
        source: Source，卡片来源。
        replace_text: ReplaceText，点击后的提示。
    """

    main_title: Optional[CardTitle] = Field(
        None,
        validation_alias="MainTitle",
        serialization_alias="MainTitle",
        description="MainTitle，标题和副标题。",
    )
    source: Optional[CardSource] = Field(
        None,
        validation_alias="Source",
        serialization_alias="Source",
        description="Source，卡片来源。",
    )
    replace_text: Optional[str] = Field(
        None,
        validation_alias="ReplaceText",
        serialization_alias="ReplaceText",
        description="ReplaceText，点击后的提示。",
    )


class TextNoticeCard(TemplateCard):
    """文本通知卡片.

    Attributes:
        card_type: CardType，文本通知。
        sub_title_text: SubTitleText，和主标题至少提供一个。
        card_action: CardAction，整卡跳转。
        emphasis_content: EmphasisContent，突出内容。
        horizontal_content_list: HorizontalContentList，最多六项。
        jump_list: JumpList，最多三项。
        action_menu: ActionMenu，右上角菜单。
        quote_area: QuoteArea，引用内容。
    """

    card_type: Literal["text_notice"] = Field(
        "text_notice",
        validation_alias="CardType",
        serialization_alias="CardType",
        description="CardType，文本通知。",
    )
    sub_title_text: Optional[str] = Field(
        None,
        validation_alias="SubTitleText",
        serialization_alias="SubTitleText",
        description="SubTitleText，和主标题至少提供一个。",
    )
    card_action: CardAction = Field(
        validation_alias="CardAction",
        serialization_alias="CardAction",
        description="CardAction，整卡跳转。",
    )
    emphasis_content: Optional[CardTitle] = Field(
        None,
        validation_alias="EmphasisContent",
        serialization_alias="EmphasisContent",
        description="EmphasisContent，突出内容。",
    )
    horizontal_content_list: Optional[list[HorizontalContent]] = Field(
        None,
        validation_alias="HorizontalContentList",
        serialization_alias="HorizontalContentList",
        max_length=6,
        description="HorizontalContentList，最多六项。",
    )
    jump_list: Optional[list[CardJump]] = Field(
        None,
        validation_alias="JumpList",
        serialization_alias="JumpList",
        max_length=3,
        description="JumpList，最多三项。",
    )
    action_menu: Optional[ActionMenu] = Field(
        None,
        validation_alias="ActionMenu",
        serialization_alias="ActionMenu",
        description="ActionMenu，右上角菜单。",
    )
    quote_area: Optional[QuoteArea] = Field(
        None,
        validation_alias="QuoteArea",
        serialization_alias="QuoteArea",
        description="QuoteArea，引用内容。",
    )

    @model_validator(mode="after")
    def _title(self) -> Self:
        """核对标题.

        Returns:
            Self: 有主标题或副标题的卡片。
        """
        if not self.sub_title_text and not (self.main_title and self.main_title.title):
            raise ValueError("Missing card title")
        return self


class NewsNoticeCard(TemplateCard):
    """图文展示卡片.

    Attributes:
        card_type: CardType，图文展示。
        card_image: CardImage，和图文区域至少提供一个。
        vertical_content_list: VerticalContentList，最多四条纵向内容。
        image_text_area: ImageTextArea，图文区域。
        card_action: CardAction，整卡跳转。
        horizontal_content_list: HorizontalContentList，最多六项。
        jump_list: JumpList，最多三项。
        action_menu: ActionMenu，右上角菜单。
        quote_area: QuoteArea，引用内容。
    """

    card_type: Literal["news_notice"] = Field(
        "news_notice",
        validation_alias="CardType",
        serialization_alias="CardType",
        description="CardType，图文展示。",
    )
    vertical_content_list: Optional[list[CardTitle]] = Field(
        None,
        validation_alias="VerticalContentList",
        serialization_alias="VerticalContentList",
        max_length=4,
        description="VerticalContentList，最多四条纵向内容。",
    )
    card_image: Optional[CardImage] = Field(
        None,
        validation_alias="CardImage",
        serialization_alias="CardImage",
        description="CardImage，和图文区域至少提供一个。",
    )
    image_text_area: Optional[ImageTextArea] = Field(
        None,
        validation_alias="ImageTextArea",
        serialization_alias="ImageTextArea",
        description="ImageTextArea，图文区域。",
    )
    card_action: CardAction = Field(
        validation_alias="CardAction",
        serialization_alias="CardAction",
        description="CardAction，整卡跳转。",
    )
    horizontal_content_list: Optional[list[HorizontalContent]] = Field(
        None,
        validation_alias="HorizontalContentList",
        serialization_alias="HorizontalContentList",
        max_length=6,
        description="HorizontalContentList，最多六项。",
    )
    jump_list: Optional[list[CardJump]] = Field(
        None,
        validation_alias="JumpList",
        serialization_alias="JumpList",
        max_length=3,
        description="JumpList，最多三项。",
    )
    action_menu: Optional[ActionMenu] = Field(
        None,
        validation_alias="ActionMenu",
        serialization_alias="ActionMenu",
        description="ActionMenu，右上角菜单。",
    )
    quote_area: Optional[QuoteArea] = Field(
        None,
        validation_alias="QuoteArea",
        serialization_alias="QuoteArea",
        description="QuoteArea，引用内容。",
    )

    @model_validator(mode="after")
    def _image(self) -> Self:
        """检查图文内容.

        Returns:
            Self: 包含图片或图文区域的卡片。
        """
        if not self.card_image and not self.image_text_area:
            raise ValueError("Missing card image")
        return self


class ButtonCard(TemplateCard):
    """按钮交互卡片.

    Attributes:
        card_type: CardType，按钮交互。
        button_list: ButtonList，最多六项。
        button_selection: ButtonSelection，下拉选项。
        action_menu: ActionMenu，右上角菜单。
        card_action: CardAction，整卡跳转。
        sub_title_text: SubTitleText，副标题。
        horizontal_content_list: HorizontalContentList，最多六项。
        quote_area: QuoteArea，引用内容。
    """

    card_type: Literal["button_interaction"] = Field(
        "button_interaction",
        validation_alias="CardType",
        serialization_alias="CardType",
        description="CardType，按钮交互。",
    )
    button_list: Optional[list[CardButton]] = Field(
        None,
        validation_alias="ButtonList",
        serialization_alias="ButtonList",
        min_length=1,
        max_length=6,
        description="ButtonList，最多六项。",
    )
    action_menu: Optional[ActionMenu] = Field(
        None,
        validation_alias="ActionMenu",
        serialization_alias="ActionMenu",
        description="ActionMenu，右上角菜单。",
    )
    button_selection: Optional[CardSelection] = Field(
        None,
        validation_alias="ButtonSelection",
        serialization_alias="ButtonSelection",
        description="ButtonSelection，下拉选项。",
    )
    card_action: Optional[CardAction] = Field(
        None,
        validation_alias="CardAction",
        serialization_alias="CardAction",
        description="CardAction，整卡跳转。",
    )
    sub_title_text: Optional[str] = Field(
        None,
        validation_alias="SubTitleText",
        serialization_alias="SubTitleText",
        description="SubTitleText，副标题。",
    )
    horizontal_content_list: Optional[list[HorizontalContent]] = Field(
        None,
        validation_alias="HorizontalContentList",
        serialization_alias="HorizontalContentList",
        max_length=6,
        description="HorizontalContentList，最多六项。",
    )
    quote_area: Optional[QuoteArea] = Field(
        None,
        validation_alias="QuoteArea",
        serialization_alias="QuoteArea",
        description="QuoteArea，引用内容。",
    )

    @model_validator(mode="after")
    def _buttons(self) -> Self:
        """确认卡片有按钮或替换文案.

        Returns:
            Self: 有效的交互卡片。
        """
        if not (self.button_list or self.replace_text):
            raise ValueError("Missing button list or replacement")
        return self


class VoteCard(TemplateCard):
    """投票选择型卡片.

    Attributes:
        card_type: CardType，投票选择。
        check_box: CheckBox，投票选项。
        submit_button: SubmitButton，提交按钮。
    """

    card_type: Literal["vote_interaction"] = Field(
        "vote_interaction",
        validation_alias="CardType",
        serialization_alias="CardType",
        description="CardType，投票选择。",
    )
    check_box: CheckBox = Field(
        validation_alias="CheckBox",
        serialization_alias="CheckBox",
        description="CheckBox，投票选项。",
    )
    submit_button: SubmitButton = Field(
        validation_alias="SubmitButton",
        serialization_alias="SubmitButton",
        description="SubmitButton，提交按钮。",
    )


class MultipleCard(TemplateCard):
    """多项选择卡片.

    Attributes:
        card_type: CardType，多项选择。
        select_list: SelectList，最多三个选择器。
        submit_button: SubmitButton，提交按钮。
    """

    card_type: Literal["multiple_interaction"] = Field(
        "multiple_interaction",
        validation_alias="CardType",
        serialization_alias="CardType",
        description="CardType，多项选择。",
    )
    select_list: list[CardSelection] = Field(
        validation_alias="SelectList",
        serialization_alias="SelectList",
        max_length=3,
        description="SelectList，最多三个选择器。",
    )
    submit_button: SubmitButton = Field(
        validation_alias="SubmitButton",
        serialization_alias="SubmitButton",
        description="SubmitButton，提交按钮。",
    )


class UpdateTemplateCardReply(_ReplyPart):
    """更新当前点击者的整张卡片.

    Attributes:
        template_card: TemplateCard，五种卡片之一。
    """

    template_card: Union[
        TextNoticeCard, NewsNoticeCard, ButtonCard, VoteCard, MultipleCard
    ] = Field(
        validation_alias="TemplateCard",
        serialization_alias="TemplateCard",
        description="TemplateCard，五种卡片之一。",
    )


Reply = Union[
    TextReply,
    ImageReply,
    VoiceReply,
    VideoReply,
    NewsReply,
    UpdateButtonReply,
    UpdateTemplateCardReply,
]
_KINDS = {
    TextReply: "text",
    ImageReply: "image",
    VoiceReply: "voice",
    VideoReply: "video",
    NewsReply: "news",
    UpdateButtonReply: "update_button",
    UpdateTemplateCardReply: "update_template_card",
}


def render_reply(
    message: AppMessage, reply: Reply, permission: str, timestamp: int
) -> bytes:
    """根据接收事件的回复权限构造明文响应.

    Args:
        message: 已校验的原始消息。
        reply: 业务处理函数返回的回复。
        permission: 当前分支允许的回复类别。
        timestamp: 生成回复的 Unix 秒。

    Returns:
        bytes: 收发双方互换后的 XML 字节。

    Raises:
        CallbackFormatError: 当前事件或卡片类型不支持该回复。
    """
    kind = _KINDS.get(type(reply))
    allowed = (
        "card"
        if isinstance(reply, (UpdateButtonReply, UpdateTemplateCardReply))
        else "message"
    )
    if not kind or permission != allowed or not message.from_user_name:
        raise CallbackFormatError("Reply not allowed for this callback")
    if isinstance(reply, UpdateButtonReply) and getattr(
        message, "card_type", None
    ) not in ("button_interaction", "vote_interaction", "multiple_interaction"):
        raise CallbackFormatError("Button update not allowed")
    fields = reply.to_payload()
    if isinstance(reply, (ImageReply, VoiceReply, VideoReply)):
        fields = {kind.title(): fields}
    elif isinstance(reply, NewsReply):
        fields = {
            "ArticleCount": len(reply.articles),
            "Articles": {"item": fields["Articles"]},
        }
    elif isinstance(reply, UpdateButtonReply):
        fields = {"Button": fields}
    return xml_bytes(
        {
            "ToUserName": message.from_user_name,
            "FromUserName": message.to_user_name,
            "CreateTime": timestamp,
            "MsgType": kind,
            **fields,
        }
    )
