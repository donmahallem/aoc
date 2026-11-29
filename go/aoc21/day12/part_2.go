package day12

import (
	"io"
)

func CountOccurrencesLimited(a []int, x int) int {
	n := 0
	for _, v := range a {
		if v == x {
			n++
			if n >= 2 {
				break
			}
		}
	}
	return n
}
func Part2(in io.Reader) (int, error) {
	adj, isBig, start, end, err := parseInput(in)
	if err != nil {
		return 0, err
	}
	n := len(adj)
	visited := make([]bool, n)
	visited[start] = true

	twiceNode := -1
	totalPaths := 0

	path := make([]int, 1, n*2)
	path[0] = start
	nextIdx := make([]int, 1, n*2)
	nextIdx[0] = 0
	usedTwice := make([]bool, 1, n*2)
	usedTwice[0] = false

	for len(path) > 0 {
		top := len(path) - 1
		node := path[top]
		neighbors := adj[node]

		if nextIdx[top] >= len(neighbors) {
			if usedTwice[top] {
				twiceNode = -1
			} else if !isBig[node] && node != start {
				visited[node] = false
			}
			path = path[:top]
			nextIdx = nextIdx[:top]
			usedTwice = usedTwice[:top]
			continue
		}

		next := neighbors[nextIdx[top]]
		nextIdx[top]++

		if next == start {
			continue
		}
		if next == end {
			totalPaths++
			continue
		}

		claimTwice := false
		if !isBig[next] {
			if visited[next] {
				if twiceNode != -1 {
					continue
				}
				twiceNode = next
				claimTwice = true
			} else {
				visited[next] = true
			}
		}

		path = append(path, next)
		nextIdx = append(nextIdx, 0)
		usedTwice = append(usedTwice, claimTwice)
	}

	return totalPaths, nil
}
