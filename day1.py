idef findTop3Ids(ids: list[int]) -> list[int]:
    frequencyMap = {}

    for id in range(len(ids)):
        frequencyMap[ids[id]] = frequencyMap.get(ids[id], 0) + 1

    return [k for k, v in sorted(frequencyMap.items(), key=lambda x: x[1], reverse=True)][:3]
