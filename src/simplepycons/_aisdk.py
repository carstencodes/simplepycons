#
# SPDX-License-Identifier: MIT
#
# Copyright (c) 2026 Carsten Igel.
#
# This file is part of simplepycons
# (see https://github.com/carstencodes/simplepycons).
#
# This file is published using the MIT license.
# Refer to LICENSE for more information
#
""""""
# pylint: disable=C0302
# Justification: Code is generated

from typing import TYPE_CHECKING

from .base_icon import Icon

if TYPE_CHECKING:
    from collections.abc import Iterable


class AiSdkIcon(Icon):
    """"""
    @property
    def name(self) -> "str":
        return "aisdk"

    @property
    def original_file_name(self) -> "str":
        return "aisdk.svg"

    @property
    def title(self) -> "str":
        return "AI SDK"

    @property
    def primary_color(self) -> "str":
        return "#000000"

    @property
    def raw_svg(self) -> "str":
        return ''' <svg xmlns="http://www.w3.org/2000/svg"
 role="img" viewBox="0 0 24 24">
    <title>AI SDK</title>
     <path d="M6.227 15.295H4.965l-.547-1.56H1.81l-.55
 1.56H0l2.376-6.59H3.85Zm3.915-5.54h-1.06v4.49h1.115v1.049H6.753v-1.048h1.124V9.754H6.81V8.705h3.33Zm10.563-1.05a3.295
 3.295 0 0 1 0 6.59H14.59a3.295 3.295 0 1 1 0-6.59zm-6.117.707a2.59
 2.59 0 1 0 0 5.177h6.12a2.59 2.59 0 0 0 0-5.177zm.09.94c.705 0
 1.185.432 1.262 1.07l-.679.037a.577.577 0 0 0-.602-.543c-.295
 0-.503.15-.49.383.008.268.32.356.657.44.713.158 1.162.462 1.162.965 0
 .604-.53.943-1.215.943-.77
 0-1.317-.428-1.36-1.1l.683-.03c.058.34.3.562.696.562.303 0
 .511-.12.504-.352-.003-.23-.2-.366-.694-.487-.69-.165-1.13-.441-1.13-.95
 0-.577.481-.94 1.205-.94m2.78.074c1.03 0 1.604.57 1.604 1.589 0
 1.013-.568 1.58-1.575 1.58h-1.12v-3.171zm2.65 1.383
 1.153-1.383h.79l-1.166 1.397 1.235
 1.772h-.77l-.91-1.318-.33.386v.932h-.71v-3.17h.71zm-3.064
 1.214h.415c.615 0 .91-.327.91-1.013
 0-.687-.294-1.013-.91-1.013h-.415Zm-14.881-.317h1.904L3.12 9.92Z" />
</svg>'''

    @property
    def guidelines_url(self) -> "str | None":
        _value: "str" = ''''''
        if len(_value) > 0:
            return _value
        return None

    @property
    def source(self) -> "str":
        return ''''''

    @property
    def license(self) -> "tuple[str | None, str | None]":
        _type: "str | None" = ''''''
        _url: "str | None" = ''''''

        if _type is not None and len(_type) == 0:
            _type = None

        if _url is not None and len(_url) == 0:
            _url = None

        return _type, _url

    @property
    def aliases(self) -> "Iterable[str]":
        yield from []
