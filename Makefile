.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1326 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1326 demo
grafico:
	./bin/ara1326 grafico assets/grafico.svg
serve:
	./bin/ara1326 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1326 grafico /tmp/ara1326-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1326-grafico-check.svg
	./bin/ara1326 demo > /dev/null
	./bin/ara1326 route exemplo/stops.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
