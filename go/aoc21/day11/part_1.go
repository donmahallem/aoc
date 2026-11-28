package day11

import (
	"io"
)

func Part1(in io.Reader) (int, error) {
	counts, adjacencyMap, err := parseInput(in)
	if err != nil {
		return 0, err
	}
	count := 0
	for range 100 {
		count += flash(counts, adjacencyMap)
	}
	return count, nil
}
