package day01

import (
	"io"
	"math"
)

func Part1(in io.Reader) (any, error) {
	data, err := parseInput(in)
	if err != nil {
		return nil, err
	}
	var v1, v2, v3 int = math.MinInt, math.MinInt, math.MinInt
	var k1, k2, k3 int
	for k, c := range data {
		if c > v1 {
			v3 = v2
			v2 = v1
			v1 = c
			k3 = k2
			k2 = k1
			k1 = k
		} else if c > v2 {
			v3 = v2
			v2 = c
			k3 = k2
			k2 = k
		} else if c > v3 {
			v3 = c
			k3 = k
		}
	}
	return k1 * k2 * k3, nil
}
