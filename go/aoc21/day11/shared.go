package day11

import (
	"bufio"
	"io"

	"github.com/donmahallem/aoc/go/aoc_utils"
)

func parseInput(in io.Reader) ([]uint8, [][]int, error) {
	var data []uint8
	expectedLineLength := -1

	adjacency := []struct{ dr, dc int }{
		{-1, -1}, {-1, 0}, {-1, 1},
		{0, -1}, {0, 1},
		{1, -1}, {1, 0}, {1, 1},
	}
	var adjancencyMap [][]int
	row := 0
	scanner := bufio.NewScanner(in)
	for scanner.Scan() {
		line := scanner.Bytes()
		if expectedLineLength == -1 {
			expectedLineLength = len(line)
			data = make([]uint8, expectedLineLength*expectedLineLength)
			adjancencyMap = make([][]int, expectedLineLength*expectedLineLength)
		} else if len(line) != expectedLineLength {
			return nil, nil, aoc_utils.NewParseErrorf("unexpected line length: got %d, want %d", len(line), expectedLineLength)
		} else if row*expectedLineLength+len(line) > expectedLineLength*expectedLineLength {
			return nil, nil, aoc_utils.NewParseErrorf("unexpected extra data")
		}
		for col := 0; col < expectedLineLength; col++ {
			if line[col] < '0' || line[col] > '9' {
				return nil, nil, aoc_utils.NewParseErrorf("unexpected character: %c", line[col])
			}
			data[row*expectedLineLength+col] = line[col] - '0'
			idx := row*expectedLineLength + col
			for _, adj := range adjacency {
				r, c := row+adj.dr, col+adj.dc
				if r >= 0 && r < expectedLineLength && c >= 0 && c < expectedLineLength {
					adjancencyMap[idx] = append(adjancencyMap[idx], r*expectedLineLength+c)
				}
			}
		}
		row++
	}
	if err := scanner.Err(); err != nil {
		return nil, nil, err
	}
	return data, adjancencyMap, nil
}

func flash(data []uint8, adjacencyMap [][]int) (flashes int) {
	flashed := make([]bool, len(data))
	var flashQueue []int
	for i := range data {
		data[i]++
		if data[i] > 9 {
			flashQueue = append(flashQueue, i)
		}
	}
	for len(flashQueue) > 0 {
		idx := flashQueue[0]
		flashQueue = flashQueue[1:]
		if flashed[idx] {
			continue
		}
		flashed[idx] = true
		flashes++
		for _, adj := range adjacencyMap[idx] {
			data[adj]++
			if data[adj] > 9 && !flashed[adj] {
				flashQueue = append(flashQueue, adj)
			}
		}
	}
	for i := range data {
		if flashed[i] {
			data[i] = 0
		}
	}
	return flashes
}
