.PHONY: examples pdf clean

examples:
	./sync-examples.sh

pdf: examples
	latexmk -pdf -shell-escape -interaction=nonstopmode -halt-on-error jds_article.tex

clean:
	latexmk -C
