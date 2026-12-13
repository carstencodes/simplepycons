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


class TurbopackIcon(Icon):
    """"""
    @property
    def name(self) -> "str":
        return "turbopack"

    @property
    def original_file_name(self) -> "str":
        return "turbopack.svg"

    @property
    def title(self) -> "str":
        return "Turbopack"

    @property
    def primary_color(self) -> "str":
        return "#FF1E56"

    @property
    def raw_svg(self) -> "str":
        return ''' <svg xmlns="http://www.w3.org/2000/svg"
 role="img" viewBox="0 0 24 24">
    <title>Turbopack</title>
     <path d="M12.254 0v3.574h7.15a1.02 1.02 0 0 1 1.022
 1.022v14.808a1.02 1.02 0 0 1-1.022 1.02h-6.568V24h8.1A3.065 3.065 0 0
 0 24 20.936V3.064A3.065 3.065 0 0 0 20.936 0zM5.252 4.8a.45.45 0 0
 0-.451.452V18.6a.45.45 0 0 0 .451.449H18.6a.45.45 0 0 0
 .449-.45V5.253a.45.45 0 0 0-.45-.451zm3.94 3.903h5.468c.271 0
 .49.217.49.488v5.47a.49.49 0 0 1-.49.49H9.191a.49.49 0 0
 1-.488-.49V9.19c0-.27.217-.488.488-.488M0 12.253v8.683a3.05 3.05 0 0
 0 .447 1.591l3.13-3.13v-7.143zm4.531 8.17-3.103 3.102c.473.3
 1.034.475 1.636.475h8.37v-3.576H4.53" />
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
