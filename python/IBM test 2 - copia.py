def getMaxRequest(endpointCapacity, incomingTraffic, k):
    n = len(endpointCapacity)
    handled = [min(endpointCapacity[i], incomingTraffic[i]) for i in range(n)]

    # Calculamos el beneficio de duplicar cada endpoint
    improvements = []
    for i in range(n):
        new_capacity = endpointCapacity[i] * 2
        improved_handling = min(new_capacity, incomingTraffic[i])
        improvement = improved_handling - handled[i]
        improvements.append((improvement, i))

    # Ordenamos por mejora descendente y tomamos los k mejores
    improvements.sort(reverse=True)

    for i in range(k):
        if improvements[i][0] > 0:  # Solo mejorar si hay ganancia
            idx = improvements[i][1]
            handled[idx] += improvements[i][0]

    return sum(handled)


n = 4
endpointCapacity = [10, 4, 3, 7]
incomingTraffic = [3, 10, 4, 5]
k = 2

print(getMaxRequest(endpointCapacity, incomingTraffic, k))  # Output: 20