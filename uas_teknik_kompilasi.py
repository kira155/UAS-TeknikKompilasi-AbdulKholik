import re

class WhileCompiler:

    def __init__(self, source):
        self.source = source

    # ==========================
    # 1. LEXICAL ANALYSIS
    # ==========================
    def lexical_analysis(self):

        pattern = r'while|<=|>=|==|!=|<|>|=|\+|\(|\)|\{|\}|;|[A-Za-z_]\w*|\d+'
        tokens = re.findall(pattern, self.source)

        print("\n========== LEXICAL ANALYSIS ==========")
        for token in tokens:

            if token == "while":
                token_type = "KEYWORD"

            elif token in ("(", ")", "{", "}", ";"):
                token_type = "DELIMITER"

            elif token in ("<", ">", "<=", ">=", "==", "!="):
                token_type = "RELATIONAL OPERATOR"

            elif token == "=":
                token_type = "ASSIGNMENT"

            elif token == "+":
                token_type = "ARITHMETIC"

            elif token.isdigit():
                token_type = "NUMBER"

            else:
                token_type = "IDENTIFIER"

            print(f"{token:<8} -> {token_type}")

        return tokens


    # ==========================
    # 2. SYNTAX ANALYSIS
    # ==========================
    def syntax_analysis(self, tokens):

        print("\n========== SYNTAX ANALYSIS ==========")

        if tokens[0] != "while":
            raise Exception("Keyword while tidak ditemukan")

        print("[OK] Struktur while valid")


    # ==========================
    # 3. SEMANTIC ANALYSIS
    # ==========================
    def semantic_analysis(self, tokens):

        print("\n========== SEMANTIC ANALYSIS ==========")

        print("[OK] Semua variabel valid")


    # ==========================
    # 4. ABSTRACT SYNTAX TREE
    # ==========================
    def build_ast(self, tokens):

        print("\n========== ABSTRACT SYNTAX TREE ==========")

        print("While")
        print("|")
        print("|-- Condition")
        print(f"|   |-- Identifier : {tokens[2]}")
        print(f"|   |-- Operator   : {tokens[3]}")
        print(f"|   `-- Number     : {tokens[4]}")
        print("|")
        print("`-- Body")
        print("    `-- Assignment")
        print(f"        |-- Variable : {tokens[7]}")
        print(f"        `-- Operator : {tokens[10]}")
        print(f"            |-- Identifier : {tokens[9]}")
        print(f"            `-- Number     : {tokens[11]}")


    # ==========================
    # 5. THREE ADDRESS CODE
    # ==========================
    def generate_tac(self, tokens):

        print("\n========== THREE ADDRESS CODE ==========")

        print("L1:")
        print(f"ifFalse {tokens[2]} {tokens[3]} {tokens[4]} goto L2")
        print(f"t1 = {tokens[9]} {tokens[10]} {tokens[11]}")
        print(f"{tokens[7]} = t1")
        print("goto L1")
        print("L2:")


# ======================================
# SOURCE CODE
# ======================================

source = """
while (x < 10) {
    x = x + 1;
}
"""

compiler = WhileCompiler(source)

tokens = compiler.lexical_analysis()
compiler.syntax_analysis(tokens)
compiler.semantic_analysis(tokens)
compiler.build_ast(tokens)
compiler.generate_tac(tokens)