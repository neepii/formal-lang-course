from antlr4 import (
    ParserRuleContext,
    InputStream,
    CommonTokenStream,
)
from antlr4.tree.Trees import Trees
from antlr4.error.ErrorListener import ErrorListener
from .generated.QueryLangParser import QueryLangParser
from .generated.QueryLangLexer import QueryLangLexer


def program_to_tree(program: str) -> tuple[ParserRuleContext, bool]:
    lexer = QueryLangLexer(InputStream(program))
    stream = CommonTokenStream(lexer)
    parser = QueryLangParser(stream)
    tree = parser.prog()
    is_valid = parser.getNumberOfSyntaxErrors() == 0
    return tree, is_valid


def nodes_count(tree: ParserRuleContext) -> int:
    children = getattr(tree, "children", None) or []
    return 1 + sum(nodes_count(i) for i in children)


def tree_to_program(tree: ParserRuleContext) -> str:
    start_idx = tree.start.start
    stop_idx = tree.stop.stop
    return tree.start.getInputStream().getText(start_idx, stop_idx)
