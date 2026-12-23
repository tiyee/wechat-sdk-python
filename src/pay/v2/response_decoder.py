"""解码微信支付 V2 的 XML 应答和账单文件."""

import xml.etree.ElementTree as ET

from ...core.response_decoder import JSONResponseDecoder
from .exceptions import PayV2SystemError


class _XMLTree(ET.TreeBuilder):
    """拒绝带有文档类型声明的支付XML文档."""

    def doctype(self, name, pubid, system):
        """拒绝包含文档类型声明的 XML 消息.

        Args:
            name: 名称。
            pubid: XML 文档类型的公共标识符。
            system: XML 文档类型的系统标识符。
        """
        raise ValueError("Unexpected XML doctype")


def _xml_fields(data: bytes, root_name: str):
    """校验支付 XML 根节点并解析业务字段.

    Args:
        data (bytes): 待处理的数据。
        root_name (str): 预期的 XML 根元素名称。

    Returns:
        按 XML 标签组织的字段字典。
    """
    try:
        root = ET.fromstring(data, parser=ET.XMLParser(target=_XMLTree()))
    except (ET.ParseError, LookupError, ValueError) as exc:
        raise PayV2SystemError("Invalid payment XML") from exc
    if root.tag != root_name:
        raise PayV2SystemError("Unexpected payment XML root")
    return _children(root)


def _children(root):
    """递归解析 XML 子节点并拒绝重复字段.

    Args:
        root: XML 根节点。

    Returns:
        当前元素的子节点字典。
    """
    result = {}
    for child in root:
        if child.tag in result:
            raise PayV2SystemError("Duplicate payment XML field")
        if child.tag == "hblist":
            result[child.tag] = [_children(item) for item in child.findall("hbinfo")]
        elif len(child):
            result[child.tag] = _children(child)
        else:
            result[child.tag] = child.text or ""
    return result


class ResponseDecoder(JSONResponseDecoder):
    """微信支付的HTTP响应解码器."""

    @staticmethod
    def xml(response):
        """解析微信支付 V2 的 XML 响应.

        Args:
            response: 原始 HTTP 响应。

        Returns:
            以 XML 元素名为键的字典。
        """
        return _xml_fields(response.content, "xml")

    @staticmethod
    def bill(response):
        """读取下载的账单原文.

        Args:
            response: 原始 HTTP 响应。

        Returns:
            账单文件的原始字节。
        """
        return response.content
