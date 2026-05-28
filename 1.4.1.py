import math
from fileinput import filename


class Vector:
    def __init__(self, components):
        if not components:
            raise ValueError
        self.components=list(components)
    def __str__(self):
        return f"({', '.join(map(str, self.components))})"
    def dimension(self):
        return len(self.components)
    def length(self):
        return math.isqrt(sum(x**2 for x in self.components)) if all(isinstance(x, int) for x in self.components) else math.sqrt(sum(x**2 for x in self.components))
    def average(self):
        return sum(self.components)/self.dimension()
    def max_component(self):
        return max(self.components)
    def min_component(self):
        return min(self.components)

def read_vectors_from_file(filename):
    vectors=[]
    with open(filename, 'r') as file:
        for line in file:
            if line.strip():
                components=list(map(float, line.split()))
                vectors.append(Vector(components))
    return vectors

def analyze_vectors(vectors, filename):
    best_dim_vector=max(vectors, key=lambda v: (v.dimension(), -v.length()))
    best_len_vector=max(vectors, key=lambda v: (v.length(), -v.dimension()))
    avg_length=sum(v.length() for v in vectors)/len(vectors)
    count_above_avg=sum(1 for v in vectors if v.length()>avg_length)
    max_max_vector=max(vectors, key=lambda v: (v.max_component(), -v.min_component()))
    min_min_vector=min(vectors, key=lambda v: (v.min_component(), -v.max_component()))
    print(f"Результати для файлу {filename}:\nВектор з найбільшою розмірністю: {best_dim_vector}\nВектор з найбільшою довжиною: {best_len_vector}\nСередня довжина вектора в наборі: {avg_length:.4f}\nКількість векторів з довжиною > середньої: {count_above_avg}\nВектор з макс. найбільшою компонентою: {max_max_vector}\nВектор з мін. найменшою компонентою: {min_min_vector}")

files=["input01.txt", "input02.txt", "input03.txt", "input04.txt"]
for f in files:
    current_vectors=read_vectors_from_file(f)
    analyze_vectors(current_vectors, f)