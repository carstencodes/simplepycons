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


class SimpleIconsStandardIcon(Icon):
    """"""
    @property
    def name(self) -> "str":
        return "simpleiconsstandard"

    @property
    def original_file_name(self) -> "str":
        return "simpleiconsstandard.svg"

    @property
    def title(self) -> "str":
        return "Simple Icons Standard"

    @property
    def primary_color(self) -> "str":
        return "#141517"

    @property
    def raw_svg(self) -> "str":
        return ''' <svg xmlns="http://www.w3.org/2000/svg"
 role="img" viewBox="0 0 24 24">
    <title>Simple Icons Standard</title>
     <path d="M15.48 1.112A6 6 0 1 0 12 12a6 6 0 0 1 5.196 9h1.678A7.5
 7.5 0 0 0 12 10.5a4.5 4.5 0 1 1 2.61-8.166ZM9 6l1.2-1.2L12 6.6
 18.3.3l1.2 1.2L12 9Zm-1.5 9v1.5H9v6H4.5V24h15v-1.5H15v-6h1.5V15Zm3
 1.5h3v6h-3Zm-6 1.5a7.5 7.5 0 0 0 .7 3h1.5a6 6 0 0 1-.7-3Z" />
</svg>'''

    @property
    def guidelines_url(self) -> "str | None":
        _value: "str" = ''''''
        if len(_value) > 0:
            return _value
        return None

    @property
    def source(self) -> "str":
        return '''https://github.com/simple-icons/standard/blob'''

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
