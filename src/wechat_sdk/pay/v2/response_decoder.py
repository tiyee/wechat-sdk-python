"""微信支付 V2响应解码：XML 支付回包、账单文件、兼容 JSON 接口。"""

import xml.etree.ElementTree as ET

from ...core.response_decoder import JSONResponseDecoder
from .exceptions import PayV2SystemError


class _XMLTree(ET.TreeBuilder):
    def doctype(self, name, pubid, system):
        raise ValueError("Unexpected XML doctype")


def _xml_fields(data: bytes, root_name: str):
    try:
        root = ET.fromstring(data, parser=ET.XMLParser(target=_XMLTree()))
    except (ET.ParseError, LookupError, ValueError) as exc:
        raise PayV2SystemError("Invalid payment XML") from exc
    if root.tag != root_name:
        raise PayV2SystemError("Unexpected payment XML root")
    return _children(root)


def _children(root):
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
    @staticmethod
    def xml(response):
        return _xml_fields(response.content, "xml")

    @staticmethod
    def bill(response):
        return response.content
