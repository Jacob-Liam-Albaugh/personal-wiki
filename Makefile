N ?= 4

all: letter wikis authors refs graph

letter:
	python3 tools/letter.py

wikis:
	python3 tools/wikis.py --write

authors:
	python3 tools/authors.py

refs:
	python3 tools/refs.py --n $(N)

graph:
	uv tool run --from graphifyy python -I tools/graph.py .

sort:
	python3 tools/inbox.py

test:
	cd tools && python3 test_tools.py

.PHONY: all letter wikis authors refs graph sort test
