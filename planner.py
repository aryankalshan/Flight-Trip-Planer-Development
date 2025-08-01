from flight import Flight

class Planner:
    def __init__(self, flights):
        num_cities = 0
        for flight in flights:
            num_cities = max(num_cities, flight.start_city, flight.end_city)
        self.graph = [[] for _ in range(num_cities + 1)]
        for flight in flights:
            self.graph[flight.start_city].append(flight)

    def least_flights_earliest_route(self, start_city, end_city, t1, t2):
        if start_city == end_city:
            return []
        queue = Queue()
        queue.enqueue((start_city, [], 0))  
        visited = [None] * len(self.graph)
    
        while not queue.is_empty():
            current_city, path, arrival_time = queue.dequeue()

            if current_city == end_city:
                return visited[end_city][2]
            for flight in self.graph[current_city]:
                if (len(path) == 0 and flight.departure_time >= t1) or \
                   (len(path) > 0 and flight.departure_time >= arrival_time + 20):
                    if flight.arrival_time <= t2:
                        new_path = path + [flight]
                        new_arrival_time = flight.arrival_time
                        new_num_flights = len(new_path)

                        if not visited[flight.end_city] or \
                           (new_num_flights < visited[flight.end_city][0] or 
                            (new_num_flights == visited[flight.end_city][0] and new_arrival_time < visited[flight.end_city][1])):
                            visited[flight.end_city] = (new_num_flights, new_arrival_time, new_path)
                            queue.enqueue((flight.end_city, new_path, new_arrival_time))
            visited[current_city] = None
        return []

    def cheapest_route(self, start_city, end_city, t1, t2):
        if start_city == end_city:
            return []
        min_heap = MinHeap()
        min_heap.insert((0, start_city, []))
        visited = [None] * len(self.graph)

        while min_heap:
            total_fare, current_city, path = min_heap.extract_min()
            if current_city == end_city:
                return path
            for flight in self.graph[current_city]:
                if (len(path) == 0 and flight.departure_time >= t1) or \
                   (len(path) > 0 and flight.departure_time >= path[-1].arrival_time + 20):
                    if flight.arrival_time <= t2:
                        new_total_fare = total_fare + flight.fare
                        new_path = path + [flight]

                        if not visited[flight.end_city] or new_total_fare < visited[flight.end_city]:
                            visited[flight.end_city] = new_total_fare
                            min_heap.insert((new_total_fare, flight.end_city, new_path))
            visited[current_city] = None
        return []

    def least_flights_cheapest_route(self, start_city, end_city, t1, t2):
        if start_city == end_city:
            return []
        min_heap = MinHeap()
        min_heap.insert((0, 0, start_city, []))  
        visited = [None] * len(self.graph)
        while min_heap:
            num_flights, total_fare, current_city, path = min_heap.extract_min()
            if current_city == end_city:
                return visited[end_city][2]
            for flight in self.graph[current_city]:
                if (len(path) == 0 and flight.departure_time >= t1) or \
                   (len(path) > 0 and flight.departure_time >= path[-1].arrival_time + 20):
                    if flight.arrival_time <= t2:
                        new_num_flights = num_flights + 1
                        new_total_fare = total_fare + flight.fare
                        new_path = path + [flight]

                        if not visited[flight.end_city] or \
                           (new_num_flights < visited[flight.end_city][0] or 
                            (new_num_flights == visited[flight.end_city][0] and new_total_fare < visited[flight.end_city][1])):
                            visited[flight.end_city] = (new_num_flights, new_total_fare, new_path)
                            min_heap.insert((new_num_flights, new_total_fare, flight.end_city, new_path))
            visited[current_city] = None

        return []

class Node:
    def __init__(self, value):
        self.value = value
        self.next = None

class Queue:
    def __init__(self):
        self.front = None
        self.rear = None

    def enqueue(self, item):
        new_node = Node(item)
        if self.rear is None:
            self.front = self.rear = new_node
        else:
            self.rear.next = new_node
            self.rear = new_node

    def dequeue(self):
        if self.is_empty():
            raise IndexError("dequeue from empty queue")
        item = self.front.value
        self.front = self.front.next
        if self.front is None:
            self.rear = None
        return item

    def is_empty(self):
        return self.front is None

class MinHeap:
    def __init__(self, array=None):
        self.array = array if array is not None else []
        self.build_heap()

    def build_heap(self):
        for i in range(len(self.array) // 2 - 1, -1, -1):
            self.heapify(i)

    def heapify(self, i):
        n = len(self.array)
        smallest = i
        left = 2 * i + 1
        right = 2 * i + 2
        if left < n and self.array[left][0] < self.array[smallest][0]:
            smallest = left
        if right < n and self.array[right][0] < self.array[smallest][0]:
            smallest = right
        if smallest != i:
            self.array[i], self.array[smallest] = self.array[smallest], self.array[i]
            self.heapify(smallest)

    def extract_min(self):
        if not self.array:
            return None
        min_val = self.array[0]
        self.array[0] = self.array[-1]
        self.array.pop()
        self.heapify(0)
        return min_val

    def insert(self, value):
        self.array.append(value)
        i = len(self.array) - 1
        while i > 0 and self.array[(i - 1) // 2][0] > self.array[i][0]:
            self.array[i], self.array[(i - 1) // 2] = self.array[(i - 1) // 2], self.array[i]
            i = (i - 1) // 2

    def __bool__(self):
        return len(self.array) > 0
