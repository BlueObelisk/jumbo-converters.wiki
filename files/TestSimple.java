import org.antlr.runtime.*;

public class TestSimple {
    public static void main(String[] args) throws Exception {
	ANTLRInputStream input = new ANTLRInputStream(System.in);
	SimpleLexer lexer = new SimpleLexer(input);
	CommonTokenStream tokens = new CommonTokenStream(lexer);
	SimpleParser parser = new SimpleParser(tokens);
	parser.main();
    }
}