package day11

import (
	"io"
)

func Part2(in io.Reader) (int, error) {
	counts, adjacencyMap, err := parseInput(in)
	if err != nil {
		return 0, err
	}
	maxFlashes := len(counts)
	for step := 1; step <= 10000; step++ {
		count := flash(counts, adjacencyMap)
		if count == maxFlashes {
			return step, nil
		}
	}
	return 0, nil
}
