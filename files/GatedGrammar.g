grammar GatedGrammar;

/* Tested with ANTLR 3.1.2 */

@lexer::members {boolean codeMode = false;}

a: B A A? '\n';

A: {codeMode}?=> 'a' {codeMode = false; System.out.println("Detected A");};
B: {!codeMode}?=> 'a' {codeMode = true; System.out.println("Detected B");};
