antlr: forth.g4
	antlr4 -Dlanguage=Python3 -no-listener -visitor forth.g4

test: antlr
	python3 -m doctest -v test.txt

clean:
	rm -f forthLexer.py forthParser.py forthVisitor.py *.tokens *.interp
	rm -rf __pycache__