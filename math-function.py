#VALIDATION

def validate_data(data):
    if data == []:
        raise ValueError("Data cannot be empty")

def count(data):
    c = 0
    for _ in data:
        c += 1
    return c

def total(data):
    s = 0
    for x in data:
        s += x
    return s

#STATISTICS

def mean(data):
    validate_data(data)
    return total(data) / count(data)

def variance(data):
    validate_data(data)
    mu = mean(data)
    s = 0
    n = count(data)
    for x in data:
        s += (x - mu) * (x - mu)
    return s / n

def square_root(number):
    x = number
    y = 1
    e = 0.000001
    while x - y > e:
        x = (x + y) / 2
        y = number / x
    return x

def std_dev(data):
    return square_root(variance(data))

def maximum(data):
    validate_data(data)
    max_val = data[0]
    for x in data:
        if x > max_val:
            max_val = x
    return max_val

def minimum(data):
    validate_data(data)
    min_val = data[0]
    for x in data:
        if x < min_val:
            min_val = x
    return min_val

def data_range(data):
    return maximum(data) - minimum(data)


#SORTING (Bubble Sort)

def sort_data(data):
    n = count(data)
    for i in range(n):
        for j in range(0, n-i-1):
            if data[j] > data[j+1]:
                temp = data[j]
                data[j] = data[j+1]
                data[j+1] = temp
    return data


#ADVANCED STATISTICS

def median(data):
    sorted_data = sort_data(data[:])
    n = count(sorted_data)
    if n % 2 == 1:
        return sorted_data[n//2]
    else:
        return (sorted_data[n//2 - 1] + sorted_data[n//2]) / 2

def mode(data):
    max_count = 0
    mode_val = data[0]
    for i in data:
        count_i = 0
        for j in data:
            if i == j:
                count_i += 1
        if count_i > max_count:
            max_count = count_i
            mode_val = i
    return mode_val

def geometric_mean(data):
    product = 1
    n = count(data)
    for x in data:
        product *= x
    return product ** (1/n)

def harmonic_mean(data):
    n = count(data)
    s = 0
    for x in data:
        s += 1/x
    return n / s

def mean_absolute_deviation(data):
    mu = mean(data)
    s = 0
    n = count(data)
    for x in data:
        if x > mu:
            s += x - mu
        else:
            s += mu - x
    return s / n

def coefficient_of_variation(data):
    return (std_dev(data) / mean(data)) * 100

def percentile(data, p):
    sorted_data = sort_data(data[:])
    n = count(sorted_data)
    index = int((p/100) * n)
    return sorted_data[index]


#ML CLASSIFICATION METRICS 

def classification_metrics(actual, predicted):
    
    if len(actual) != len(predicted):
        raise ValueError("Lists must be same length")
    
    TP = TN = FP = FN = 0
    
    for i in range(len(actual)):
        if actual[i] == 1 and predicted[i] == 1:
            TP += 1
        elif actual[i] == 0 and predicted[i] == 0:
            TN += 1
        elif actual[i] == 0 and predicted[i] == 1:
            FP += 1
        elif actual[i] == 1 and predicted[i] == 0:
            FN += 1

    total = TP + TN + FP + FN

    accuracy = (TP + TN) / total if total != 0 else 0
    precision = TP / (TP + FP) if (TP + FP) != 0 else 0
    recall = TP / (TP + FN) if (TP + FN) != 0 else 0
    f1 = (2 * precision * recall / (precision + recall)) if (precision + recall) != 0 else 0

    return TP, TN, FP, FN, accuracy, precision, recall, f1


#EXAMPLE

data = [2, 4, 6, 8, 10, 2, 6]

print("Mean:", mean(data))
print("Variance:", variance(data))
print("Standard Deviation:", std_dev(data))
print("Maximum:", maximum(data))
print("Minimum:", minimum(data))
print("Range:", data_range(data))
print("Median:", median(data))
print("Mode:", mode(data))
print("Geometric Mean:", geometric_mean(data))
print("Harmonic Mean:", harmonic_mean(data))
print("MAD:", mean_absolute_deviation(data))
print("CV:", coefficient_of_variation(data))
print("90th Percentile:", percentile(data, 90))

actual =    [1,0,1,1,0,1,0,0,1,1]
predicted = [1,0,1,0,0,1,0,1,1,0]

TP, TN, FP, FN, acc, prec, rec, f1 = classification_metrics(actual, predicted)

print("\nTP:", TP)
print("TN:", TN)
print("FP:", FP)
print("FN:", FN)
print("Accuracy:", acc)
print("Precision:", prec)
print("Recall:", rec)
print("F1 Score:", f1)