from antlr4 import (
    ParserRuleContext,
    InputStream,
    CommonTokenStream,
    Token,
)
from antlr4.error.ErrorListener import ErrorListener
from antlr4.tree.Tree import ParseTreeWalker
from antlr4.tree.Trees import Trees

from .generated.QueryLangParser import QueryLangParser
from .generated.QueryLangLexer import QueryLangLexer
from .generated.QueryLangListener import QueryLangListener


class HasErrorListener(ErrorListener):

    def __init__(self):
        self.has_error = False

    def syntaxError(self, recognizer, offendingSymbol, line, column, msg, e):
        self.has_error = True


class ProgramTextListener(QueryLangListener):

    def __init__(self):
        super().__init__()
        self.tokens = []

    def visitTerminal(self, node):
        if node.symbol.type != Token.EOF:
            self.tokens.append(node.getText())


def program_to_tree(program: str) -> tuple[ParserRuleContext, bool]:
    # Grammarinator serializes the EOF token as a literal "<EOF>". Strip it
    # before lexing so it is not reported as a lexer error for valid programs.
    program = program.replace("<EOF>", "")

    lexer = QueryLangLexer(InputStream(program))
    lexer.removeErrorListeners()
    lexer_errors = HasErrorListener()
    lexer.addErrorListener(lexer_errors)

    stream = CommonTokenStream(lexer)
    parser = QueryLangParser(stream)
    tree = parser.prog()
    is_valid = parser.getNumberOfSyntaxErrors() == 0 and not lexer_errors.has_error
    return tree, is_valid


def nodes_count(tree: ParserRuleContext) -> int:
    return len(Trees.descendants(tree))


def tree_to_program(tree: ParserRuleContext) -> str:
    listener = ProgramTextListener()
    ParseTreeWalker().walk(listener, tree)
    return " ".join(listener.tokens)
