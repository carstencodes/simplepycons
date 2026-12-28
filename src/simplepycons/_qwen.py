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


class QwenIcon(Icon):
    """"""
    @property
    def name(self) -> "str":
        return "qwen"

    @property
    def original_file_name(self) -> "str":
        return "qwen.svg"

    @property
    def title(self) -> "str":
        return "QWen"

    @property
    def primary_color(self) -> "str":
        return "#082DFF"

    @property
    def raw_svg(self) -> "str":
        return ''' <svg xmlns="http://www.w3.org/2000/svg"
 role="img" viewBox="0 0 24 24">
    <title>QWen</title>
     <path d="M19.92
 2.826h-5.906c0-.251-.065-.503-.195-.727l-.791-1.37A1.454 1.454 0 0 0
 11.768 0h-1.58a1.454 1.454 0 0 0-1.26.727L6.506 4.92a1.454 1.454 0 0
 0 0 1.455l.791 1.37a1.454 1.454 0 0 0 1.26.727h11.361a1.454 1.454 0 0
 0 1.26-.727l.791-1.37a1.454 1.454 0 0 0 0-1.455l-.791-1.37a1.454
 1.454 0 0 0-1.26-.727ZM.398 9.906l2.952 5.115a1.454 1.454 0 0
 0-.533.533l-.791 1.37a1.454 1.454 0 0 0 0 1.455l.791 1.37a1.454 1.454
 0 0 0 1.26.727h4.84a1.454 1.454 0 0 0 1.26-.727l.791-1.37a1.454 1.454
 0 0 0 0-1.455L5.287 7.085a1.454 1.454 0 0 0-1.26-.727h-1.58a1.454
 1.454 0 0 0-1.26.727l-.791 1.37a1.454 1.454 0 0 0 0 1.455Zm15.894
 13.368 2.952-5.115c.218.126.467.195.727.195h1.58a1.454 1.454 0 0 0
 1.26-.727l.791-1.37a1.454 1.454 0 0 0 0-1.455L21.18 10.61a1.454 1.454
 0 0 0-1.26-.727h-1.58a1.454 1.454 0 0 0-1.26.727l-5.681 9.839a1.454
 1.454 0 0 0 0 1.455l.791 1.37a1.454 1.454 0 0 0 1.26.726h1.58a1.454
 1.454 0 0 0 1.26-.726Z" />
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
