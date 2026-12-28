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


class DeepgramIcon(Icon):
    """"""
    @property
    def name(self) -> "str":
        return "deepgram"

    @property
    def original_file_name(self) -> "str":
        return "deepgram.svg"

    @property
    def title(self) -> "str":
        return "Deepgram"

    @property
    def primary_color(self) -> "str":
        return "#E042FF"

    @property
    def raw_svg(self) -> "str":
        return ''' <svg xmlns="http://www.w3.org/2000/svg"
 role="img" viewBox="0 0 24 24">
    <title>Deepgram</title>
     <path d="M0 21.326c3.731-.777 4.477-2.269
 4.477-6.373V9.047c0-4.104-.746-5.596-4.477-6.373L.684.497c2.86.622
 4.197.622 5.534.622 1.088 0 2.176-.124 3.233-.249 1.057-.124
 2.114-.248 3.233-.248C19.119.622 24 5.409 24 12s-4.881 11.378-11.316
 11.378c-1.119
 0-2.176-.124-3.233-.248-1.057-.125-2.145-.249-3.233-.249-1.337
 0-2.674 0-5.534.622zm12.684-.404c4.321 0 6.839-3.326
 6.839-8.922s-2.518-8.922-6.839-8.922c-2.674 0-4.352 1.461-4.352
 5.969v5.906c0 4.508 1.678 5.969 4.352 5.969" />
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
