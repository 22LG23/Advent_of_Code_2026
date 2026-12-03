def fulminatingFarmland(instruction: str) -> int:
    colorToDistance = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

    previousPosition = 0
    totalDistance = 0

    for color in instruction:
        currentPosition = colorToDistance[color]

        if currentPosition > previousPosition:
            totalDistance += currentPosition - previousPosition
        else:
            totalDistance += (6 - previousPosition) + currentPosition

        previousPosition = currentPosition

    return totalDistance