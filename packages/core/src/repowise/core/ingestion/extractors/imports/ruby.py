"""Ruby imports."""

from __future__ import annotations

from tree_sitter import Node

from ...models import Import
from ._types import ImportExtractor
from .generic import _generic_import


def _ruby_statement(
    stmt_node: Node, module_node: Node, module_text: str, raw: str, language: str, src: str
) -> list[Import]:
    # ``require_relative 'helper'`` looks beside the file, ``require 'helper'``
    # on the load path: the path itself has to say which one it is.
    if raw.startswith("require_relative") and not module_text.startswith((".", "/")):
        module_text = f"./{module_text}"
    return [_generic_import(stmt_node, module_text, raw, language, src)]


RUBY_IMPORTS = ImportExtractor(statement=_ruby_statement)
