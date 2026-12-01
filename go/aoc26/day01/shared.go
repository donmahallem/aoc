package day01

import (
	"bufio"
	"io"

	"github.com/donmahallem/aoc/go/aoc_utils"
)

func parseInput(in io.Reader) (map[int]int, error) {
	scanner := bufio.NewScanner(in)
	counter := make(map[int]int, 512)
	for scanner.Scan() {
		var d int
		for _, ch := range scanner.Bytes() {
			if ch < '0' || ch > '9' {
				return nil, aoc_utils.NewUnexpectedInputError(ch)
			}
			d = d*10 + int(ch-'0')
		}
		counter[d]++
	}
	if err := scanner.Err(); err != nil {
		return nil, err
	}
	return counter, nil
}
