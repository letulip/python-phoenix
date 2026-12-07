FAMILY = dict(
    id="gym.deque-heapq", order=17, tier=1,
    title_en="deque and heapq", title_ru="deque и heapq",
    rule_en="list.pop(0) shifts every item, O(n); deque.popleft() is O(1), so queues are deques. deque(maxlen=n) keeps "
            "only the last n items. heapq.nlargest(k, xs) and nsmallest(k, xs) give the top k without sorting "
            "everything; heappush and heappop keep the smallest item first.",
    rule_ru="list.pop(0) сдвигает все элементы, O(n); deque.popleft() – O(1), поэтому очереди – это deque. deque(maxlen=n) "
            "хранит только последние n элементов. heapq.nlargest(k, xs) и nsmallest(k, xs) дают первые k без полной "
            "сортировки; heappush и heappop держат наименьший элемент первым.",
    phrase_en="For a queue I'd use a deque, and for the top k a heap, not a full sort.",
    concepts=["deque", "heapq", "list-methods"],
)
