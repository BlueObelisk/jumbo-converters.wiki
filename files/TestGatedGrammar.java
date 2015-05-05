import org.antlr.runtime.*;

public class TestGatedGrammar {
    public static void main(String[] args) throws Exception {
	ANTLRInputStream input = new ANTLRInputStream(System.in);
	GatedGrammarLexer lexer = new GatedGrammarLexer(input);
	CommonTokenStream tokens = new CommonTokenStream(lexer);
	GatedGrammarParser parser = new GatedGrammarParser(tokens);
	parser.a();
    }
}