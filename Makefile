PYTHON ?= python3
DASM ?= dasm

.PHONY: all clean
all:
	$(PYTHON) tools/build.py --dasm $(DASM)

clean:
	rm -rf build
