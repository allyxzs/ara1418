.PHONY: test demo grafico serve assets check clean
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1418 demo
grafico:
	./bin/ara1418 grafico assets/grafico.svg
serve:
	./bin/ara1418 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1418 grafico /tmp/ara1418-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1418-grafico-check.svg
	./bin/ara1418 demo > /dev/null
	./bin/ara1418 plan exemplo/comets.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
