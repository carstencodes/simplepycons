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


class SinglepathIcon(Icon):
    """"""
    @property
    def name(self) -> "str":
        return "singlepath"

    @property
    def original_file_name(self) -> "str":
        return "singlepath.svg"

    @property
    def title(self) -> "str":
        return "Singlepath"

    @property
    def primary_color(self) -> "str":
        return "#315BFF"

    @property
    def raw_svg(self) -> "str":
        return ''' <svg xmlns="http://www.w3.org/2000/svg"
 role="img" viewBox="0 0 24 24">
    <title>Singlepath</title>
     <path d="M17.25 0h5Q24 0 24 1.75v5q0 1.75-1.75 1.75h-5q-1.75
 0-1.75-1.75v-.375h-8a1.75 1.75 0 0 0 0 3.5h9a6 6 0 0 1 0
 12h-8v.375Q8.5 24 6.75 24h-5Q0 24 0 22.25v-5q0-1.75 1.75-1.75h5q1.75
 0 1.75 1.75v.375h8a1.75 1.75 0 0 0 0-3.5h-9a6 6 0 0 1
 0-12h8V1.75Q15.5 0 17.25 0m1 2.375q-.375 0-.375.375v3q0
 .375.375.375h3q.375 0 .375-.375v-3q0-.375-.375-.375Zm-15.5 15.5q-.375
 0-.375.375v3q0 .375.375.375h3q.375 0 .375-.375v-3q0-.375-.375-.375Z"
 />
</svg>'''

    @property
    def guidelines_url(self) -> "str | None":
        _value: "str" = ''''''
        if len(_value) > 0:
            return _value
        return None

    @property
    def source(self) -> "str":
        return '''https://github.com/LitoMore/singlepath/blob/6'''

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
