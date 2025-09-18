.PHONY: run clean

run:
	python main.py library.txt

clean:
	rm -rf __pycache__