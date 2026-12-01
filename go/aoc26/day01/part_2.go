package day01

import (
	"io"
	"slices"
)

func Part2(in io.Reader) (any, error) {
	data, err := parseInput(in)
	if err != nil {
		return nil, err
	}
	keys := make([]int, 0, len(data))
	for k := range data {
		keys = append(keys, k)
	}
	slices.SortFunc(keys, func(a, b int) int {
		return data[a] - data[b]
	})
	return keys[0] * keys[1] * keys[2], nil
}
