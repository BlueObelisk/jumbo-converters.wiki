grammar Simple;

/* Tested with ANTLR 3.1.2 */

options {
	language = Java;
}

main: NOT_EQUAL NOT_COMMA;

NOT_EQUAL: ~('=');
NOT_COMMA: ~(',');
