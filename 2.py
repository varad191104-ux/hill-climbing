import random

def main():
    n = int(input("Enter number of cities: "))
    tsp = []

    print("Enter the distance matrix row by row:")
    for i in range(n):
        row = list(map(int, input().split()))
        tsp.append(row)

    solution, length = hillClimbing(tsp, restarts=100)

    print("\nBest Route Found:", solution)
    print("Minimum Distance:", length)

def hillClimbing(tsp, restarts=50):
    best_global_solution = None
    best_global_length = float('inf')

    for _ in range(restarts):
        currentSolution = randomSolution(len(tsp))
        currentRouteLength = routeLength(tsp, currentSolution)

        while True:
            neighbours = getNeighbours(currentSolution)
            bestNeighbour, bestNeighbourLength = getBestNeighbour(tsp, neighbours)

            if bestNeighbourLength < currentRouteLength:
                currentSolution = bestNeighbour
                currentRouteLength = bestNeighbourLength
            else:
                break

        if currentRouteLength < best_global_length:
            best_global_length = currentRouteLength
            best_global_solution = currentSolution

    return best_global_solution, best_global_length

def randomSolution(n):
    solution = list(range(n))
    random.shuffle(solution)
    return solution

def routeLength(tsp, route):
    total = 0
    for i in range(len(route)):
        fromCity = route[i]
        toCity = route[(i + 1) % len(route)]
        total += tsp[fromCity][toCity]
    return total

def getNeighbours(route):
    neighbours = []
    for i in range(len(route)):
        for j in range(i + 1, len(route)):
            neighbour = route[:]
            neighbour[i], neighbour[j] = neighbour[j], neighbour[i]
            neighbours.append(neighbour)
    return neighbours

def getBestNeighbour(tsp, neighbours):
    best = neighbours[0]
    bestLength = routeLength(tsp, best)

    for n in neighbours:
        length = routeLength(tsp, n)
        if length < bestLength:
            best = n
            bestLength = length

    return best, bestLength

if __name__ == "__main__":
    main()

