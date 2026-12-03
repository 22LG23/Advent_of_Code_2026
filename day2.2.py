def fulminatingFarmland(instruction: str) -> int:
    colorToDistance = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

    remaining = list(instruction)
    previousPosition = 0
    totalDistance = 0

    while remaining:
        color = max(remaining, key=lambda c: ((colorToDistance[c] - previousPosition) % 6 or 6))

        currentPosition = colorToDistance[color]

        if currentPosition > previousPosition:
            totalDistance += currentPosition - previousPosition
        else:
            totalDistance += (6 - previousPosition) + currentPosition

        previousPosition = currentPosition
        remaining.remove(color)

    return totalDistance
