package day12

import (
	"io"
)

func Part1(in io.Reader) (int, error) {
	adj, isBig, start, end, err := parseInput(in)
	if err != nil {
		return 0, err
	}
	n := len(adj)
	visited := make([]bool, n)
	visited[start] = true

	totalPaths := 0

	path := make([]int, 1, n*2)
	path[0] = start
	nextIdx := make([]int, 1, n*2)
	nextIdx[0] = 0

	for len(path) > 0 {
		top := len(path) - 1
		node := path[top]
		neighbors := adj[node]

		if nextIdx[top] >= len(neighbors) {
			if !isBig[node] && node != start {
				visited[node] = false
			}
			path = path[:top]
			nextIdx = nextIdx[:top]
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

		if !isBig[next] {
			if visited[next] {
				continue
			}
			visited[next] = true
		}

		path = append(path, next)
		nextIdx = append(nextIdx, 0)
	}

	return totalPaths, nil
}
