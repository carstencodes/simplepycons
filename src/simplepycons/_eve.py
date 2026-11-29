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


class EveIcon(Icon):
    """"""
    @property
    def name(self) -> "str":
        return "eve"

    @property
    def original_file_name(self) -> "str":
        return "eve.svg"

    @property
    def title(self) -> "str":
        return "eve"

    @property
    def primary_color(self) -> "str":
        return "#000000"

    @property
    def raw_svg(self) -> "str":
        return ''' <svg xmlns="http://www.w3.org/2000/svg"
 role="img" viewBox="0 0 24 24">
    <title>eve</title>
     <path d="M0 8.25v1.2h10.725v-1.2Zm16 0-6 7.5h1.6l5-6.3H24v-1.2ZM0
 11.4v1.2h5.5v-1.2Zm18.5 0v1.2H24v-1.2ZM0 14.55v1.2h6.5v-1.2Zm17.5
 0v1.2H24v-1.2Z" />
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
