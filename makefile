.PHONY: all build test clean

all: build test

build: glucose

glucose:
	cd glucosefolder/simp && make r 2>/dev/null
	cp glucosefolder/simp/glucose_release ./glucose

test: test_builder.out test_e2e.out

test_builder.out: test_builder.py dimacs_builder.py
	python3 test_builder.py > test_builder.out
	cat test_builder.out

test_e2e.out: test_e2e.py set_splitting_SAT.py glucose
	python3 test_e2e.py > test_e2e.out
	cat test_e2e.out

runtest-%: %
	python3 $< > $<.out
	cat $<.out

clean:
	rm -f glucose preprocessed.cnf.gz *.out
	cd glucosefolder/simp && make clean
