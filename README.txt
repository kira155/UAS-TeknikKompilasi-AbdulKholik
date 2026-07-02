# Final Project - Teknik Kompilasi
## Simulasi Tahapan Kompilasi Menggunakan Python (While Loop)

![Python](https://img.shields.io/badge/Python-3.x-blue.svg)
![Status](https://img.shields.io/badge/Project-Final%20Assignment-success)

## Deskripsi

Proyek ini merupakan implementasi sederhana dari tahapan proses kompilasi menggunakan bahasa **Python**.

Konstruksi sintaksis yang dipilih adalah **Perulangan (While Loop)**.

Program ini mensimulasikan proses yang dilakukan compiler mulai dari:

- Lexical Analysis
- Syntax Analysis
- Semantic Analysis
- Abstract Syntax Tree (AST)
- Three Address Code (TAC)

---

# Struktur Grammar (BNF)

```bnf
<while_stmt> ::= "while" "(" <condition> ")" "{" <statement> "}"

<condition> ::= <identifier> <relop> <number>

<statement> ::= <identifier> "=" <identifier> "+" <number>

<identifier> ::= letter(letter|digit)*

<relop> ::= "<" | ">" | "<=" | ">=" | "==" | "!="
```

---

# Contoh Source Code

```c
while (x < 10) {
    x = x + 1;
}
```

---

# Tahapan Kompilasi

## 1. Lexical Analysis

Memecah source code menjadi token seperti:

- Keyword
- Identifier
- Operator
- Number
- Delimiter

Contoh output:

```
while      : KEYWORD
(          : DELIMITER
x          : IDENTIFIER
<          : RELATIONAL_OPERATOR
10         : NUMBER
```

---

## 2. Syntax Analysis

Melakukan pengecekan struktur program berdasarkan grammar yang telah ditentukan.

Output:

```
[OK] Syntax Valid
```

---

## 3. Semantic Analysis

Melakukan validasi sederhana terhadap penggunaan variabel.

Output:

```
[OK] Semantic Valid
```

---

## 4. Abstract Syntax Tree (AST)

Representasi struktur program dalam bentuk pohon.

```
While
|
|-- Condition
|   |-- Identifier : x
|   |-- Operator   : <
|   `-- Number     : 10
|
`-- Body
    `-- Assignment
        |-- Variable : x
        `-- Operator : +
            |-- Identifier : x
            `-- Number     : 1
```

---

## 5. Three Address Code (TAC)

Hasil translasi AST menjadi kode antara.

```
L1:
ifFalse x < 10 goto L2
t1 = x + 1
x = t1
goto L1
L2:
```

---

# Struktur Project

```
Final-Compiler-Project/
│
├── uas_teknik_kompilasi.py
├── README.md
└── Dokumentasi.pdf



# Teknologi

- Python 3
- Regular Expression (Regex)

---

# Konsep Compiler yang Digunakan

- Lexical Analyzer
- Syntax Analyzer
- Semantic Analyzer
- Abstract Syntax Tree (AST)
- Three Address Code (TAC)

---

# Hasil Program

Program akan menghasilkan:

- Daftar Token
- Validasi Syntax
- Validasi Semantic
- Abstract Syntax Tree (AST)
- Three Address Code (TAC)

---

# Mata Kuliah

**Teknik Kompilasi**

 Ujian Akhir Semester (UAS)

---

# Author

Nama : **ABDUL KHOLIK**

NIM : **231011400097**

