package day12

import (
	"bufio"
	"io"
	"strings"

	"github.com/donmahallem/aoc/go/aoc_utils"
)

func parseInput(inputData io.Reader) (adj [][]int, isBig []bool, start, end int, err error) {
	lookupTable := make(map[string]int, 64)
	lookupTable["start"] = 0
	lookupTable["end"] = 1
	adj = make([][]int, 2, 128)
	adj[0] = []int{}
	adj[1] = []int{}
	isBig = make([]bool, 2, 128)
	isBig[0] = false
	isBig[1] = false
	start = 0
	end = 1

	scanner := bufio.NewScanner(inputData)
	for scanner.Scan() {
		line := strings.TrimSpace(scanner.Text())
		if len(line) == 0 {
			continue
		}
		parts := strings.SplitN(line, "-", 2)
		if len(parts) != 2 {
			err = aoc_utils.NewParseErrorf("No seperator found in line: %s", line)
			return
		}
		leftKey := parts[0]
		rightKey := parts[1]
		leftIdx, ok := lookupTable[leftKey]
		if !ok {
			leftIdx = len(adj)
			lookupTable[leftKey] = leftIdx
			adj = append(adj, []int{})
			isBig = append(isBig, leftKey[0] >= 'A' && leftKey[0] <= 'Z')
		}
		rightIdx, ok := lookupTable[rightKey]
		if !ok {
			rightIdx = len(adj)
			lookupTable[rightKey] = rightIdx
			adj = append(adj, []int{})
			isBig = append(isBig, rightKey[0] >= 'A' && rightKey[0] <= 'Z')
		}
		adj[leftIdx] = append(adj[leftIdx], rightIdx)
		adj[rightIdx] = append(adj[rightIdx], leftIdx)
	}
	if err = scanner.Err(); err != nil {
		return
	}
	return
}
