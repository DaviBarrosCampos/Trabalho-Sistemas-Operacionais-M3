CXX = g++
CXXFLAGS = -std=c++17 -Wall -Wextra -pedantic

.PHONY: all run clean

all: simulador

simulador: main.cpp
	$(CXX) $(CXXFLAGS) main.cpp -o simulador

run: simulador
	./simulador

clean:
	rm -f simulador
