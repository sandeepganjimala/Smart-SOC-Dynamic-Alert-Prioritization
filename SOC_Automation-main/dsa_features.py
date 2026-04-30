def dp_alert_prioritization(detections, time_capacity):
    """
    Dynamic Programming approach for 0/1 Knapsack.
    Maximizes the total severity score of alerts investigated within a given time capacity.
    
    :param detections: List of detection dictionaries (each must have 'severity_score' and 'resolution_time')
    :param time_capacity: Total time available for the analyst shift (in minutes)
    :return: A tuple (max_severity, selected_detections)
    """
    n = len(detections)
    # DP table: dp[i][w] represents max severity using first i items and weight limit w
    dp = [[0 for _ in range(time_capacity + 1)] for _ in range(n + 1)]
    
    for i in range(1, n + 1):
        item = detections[i - 1]
        weight = item.get("resolution_time", 10)
        value = item.get("severity_score", 50)
        
        for w in range(1, time_capacity + 1):
            if weight <= w:
                # Max of including the item or not including the item
                dp[i][w] = max(value + dp[i - 1][w - weight], dp[i - 1][w])
            else:
                dp[i][w] = dp[i - 1][w]
                
    # Reconstruct the optimal set of alerts
    res = dp[n][time_capacity]
    max_severity = res
    w = time_capacity
    selected_detections = []
    
    for i in range(n, 0, -1):
        if res <= 0:
            break
        # If the result came from including the item
        if res != dp[i - 1][w]:
            item = detections[i - 1]
            selected_detections.append(item)
            res -= item.get("severity_score", 50)
            w -= item.get("resolution_time", 10)
            
    # Return reversed because we reconstructed backwards
    return max_severity, selected_detections[::-1]


def greedy_alert_prioritization(detections, time_capacity):
    """
    Greedy approach approximation for Alert Prioritization.
    Sorts alerts by severity-to-time ratio and picks the highest ratio first.
    
    :param detections: List of detection dictionaries
    :param time_capacity: Total time available (in minutes)
    :return: A tuple (total_severity, selected_detections)
    """
    # Create a copy so we don't modify the original list in-place
    detections_copy = list(detections)
    
    # Sort by value/weight ratio descending
    # Using small fallback values in case keys are missing
    detections_copy.sort(
        key=lambda x: x.get("severity_score", 50) / x.get("resolution_time", 10), 
        reverse=True
    )
    
    total_severity = 0
    total_time = 0
    selected_detections = []
    
    for item in detections_copy:
        weight = item.get("resolution_time", 10)
        value = item.get("severity_score", 50)
        
        if total_time + weight <= time_capacity:
            selected_detections.append(item)
            total_severity += value
            total_time += weight
            
    return total_severity, selected_detections
