def third_element(t):
    """Return a tuple's third element; reject wrong types or short tuples."""
    if not isinstance(t, tuple):
        raise TypeError("Input must be a tuple")
    if len(t) < 3:
        raise IndexError("Tuple must contain at least three elements")
    return t[2]


def reverse_pair(t):
    """Return a two-element tuple in reverse order."""
    if not isinstance(t, tuple):
        raise TypeError("Input must be a tuple")
    if len(t) != 2:
        raise ValueError("Tuple must contain exactly two elements")
    return t[::-1]


def middle_element_of_list(a):
    """Return the middle element, choosing the left middle for even lengths."""
    if not isinstance(a, list):
        raise TypeError("Input must be a list")
    if not a:
        raise IndexError("List must not be empty")
    return a[(len(a) - 1) // 2]


def unique_elements(a):
    """Return the unique elements of a list as a set."""
    if not isinstance(a, list):
        raise TypeError("Input must be a list")
    return set(a)


def contains_duplicates(a):
    """Return whether a list contains duplicate elements."""
    if not isinstance(a, list):
        raise TypeError("Input must be a list")
    return len(a) != len(set(a))


def is_superset(a, b):
    """Return whether set a contains every element of set b."""
    if not isinstance(a, set) or not isinstance(b, set):
        raise TypeError("Both inputs must be sets")
    return a.issuperset(b)


def is_subset(a, b):
    """Return whether every element of set a is in set b."""
    if not isinstance(a, set) or not isinstance(b, set):
        raise TypeError("Both inputs must be sets")
    return a.issubset(b)


def is_disjoint(a, b):
    """Return whether two sets have no elements in common."""
    if not isinstance(a, set) or not isinstance(b, set):
        raise TypeError("Both inputs must be sets")
    return a.isdisjoint(b)


def most_frequent_value_or_values(d):
    """Return a set of the most frequent dictionary values, including ties."""
    if not isinstance(d, dict):
        raise TypeError("Input must be a dictionary")
    if not d:
        return set()

    frequencies = {}
    for value in d.values():
        frequencies[value] = frequencies.get(value, 0) + 1
    highest = max(frequencies.values())
    return {value for value, count in frequencies.items() if count == highest}


def key_is_in_both_dictionaries(d1, d2, key):
    """Return whether key appears in both dictionaries."""
    if not isinstance(d1, dict) or not isinstance(d2, dict):
        raise TypeError("Both inputs must be dictionaries")
    return key in d1 and key in d2


def word_frequencies(s):
    """Count whitespace-separated words, preserving case and punctuation."""
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
    frequencies = {}
    for word in s.split():
        frequencies[word] = frequencies.get(word, 0) + 1
    return frequencies


def _assert_raises(exception_type, func, *args):
    try:
        func(*args)
        assert False, "Expected exception not raised"
    except exception_type:
        assert True


def test_third_element():
    assert third_element((1, 2, 3, 4)) == 3
    _assert_raises(IndexError, third_element, (1, 2))
    _assert_raises(IndexError, third_element, (1,))
    _assert_raises(TypeError, third_element, "not a tuple")
    _assert_raises(TypeError, third_element, [1, 2, 3])


def test_reverse_pair():
    assert reverse_pair((1, 2)) == (2, 1)
    _assert_raises(ValueError, reverse_pair, (1, 2, 3))
    _assert_raises(ValueError, reverse_pair, (1,))
    _assert_raises(TypeError, reverse_pair, [1, 2])
    _assert_raises(TypeError, reverse_pair, "not a tuple")


def test_middle_element_of_list():
    assert middle_element_of_list([1, 2, 3]) == 2
    assert middle_element_of_list([1, 2]) == 1
    assert middle_element_of_list([10, 20, 30, 40]) == 20
    assert middle_element_of_list([5] * 500) == 5
    _assert_raises(IndexError, middle_element_of_list, [])
    _assert_raises(TypeError, middle_element_of_list, (1, 2))
    _assert_raises(TypeError, middle_element_of_list, "not a list")


def test_unique_elements():
    assert unique_elements([1, 2, 2, 3]) == {1, 2, 3}
    assert unique_elements([1, 1, 1]) == {1}
    assert unique_elements([]) == set()
    assert unique_elements([1, 2, 3, 4, 5]) == {1, 2, 3, 4, 5}
    assert unique_elements(
        [False, 3, "dog", False, "dog"]) == {False, 3, "dog"}
    _assert_raises(TypeError, unique_elements, "not a list")
    _assert_raises(TypeError, unique_elements, {1, 2, 3})


def test_contains_duplicates():
    assert contains_duplicates([1, 2, 2]) is True
    assert contains_duplicates([1, 2, 3]) is False
    _assert_raises(TypeError, contains_duplicates, "not a list")
    _assert_raises(TypeError, contains_duplicates, {1, 2, 3})


def test_is_superset():
    assert is_superset({1, 2}, {1}) is True
    assert is_superset({1}, {1, 2}) is False
    _assert_raises(TypeError, is_superset, {1}, "not a set")


def test_is_subset():
    assert is_subset({1}, {1, 2}) is True
    assert is_subset({1, 2}, {1}) is False
    _assert_raises(TypeError, is_subset, "not a set", {1})


def test_is_disjoint():
    assert is_disjoint({1}, {2}) is True
    assert is_disjoint({1}, {1}) is False
    _assert_raises(TypeError, is_disjoint, {1}, "not a set")
    _assert_raises(TypeError, is_disjoint, "not a set", {1})


def test_most_frequent_value_or_values():
    assert most_frequent_value_or_values({'a': 1, 'b': 2, 'c': 1}) == {1}
    assert most_frequent_value_or_values({'a': 1, 'b': 2, 'c': 2}) == {2}
    assert most_frequent_value_or_values(
        {'a': 1, 'b': 1, 'c': 2, 'd': 2}) == {1, 2}
    assert most_frequent_value_or_values({}) == set()
    _assert_raises(TypeError, most_frequent_value_or_values, "not a dict")


def test_key_is_in_both_dictionaries():
    assert key_is_in_both_dictionaries(
        {'a': 1, 'b': 2}, {'b': 3, 'c': 4}, 'b') is True
    assert key_is_in_both_dictionaries(
        {'a': 1}, {'b': 2}, 'a') is False
    _assert_raises(
        TypeError,
        key_is_in_both_dictionaries, "not a dict", {'b': 2}, 'b')
    _assert_raises(
        TypeError,
        key_is_in_both_dictionaries, {'a': 1}, "not a dict", 'a')


def test_word_frequencies():
    assert word_frequencies("hello world hello") == {'hello': 2, 'world': 1}
    assert word_frequencies("a b a c b a") == {'a': 3, 'b': 2, 'c': 1}
    assert word_frequencies("test test test") == {'test': 3}
    assert word_frequencies("") == {}
    _assert_raises(TypeError, word_frequencies, 12345)
    _assert_raises(TypeError, word_frequencies, ["not", "a", "string"])
    _assert_raises(TypeError, word_frequencies, {"not": "a string"})


if __name__ == "__main__":
    test_third_element()
    test_reverse_pair()
    test_middle_element_of_list()
    test_unique_elements()
    test_contains_duplicates()
    test_is_superset()
    test_is_subset()
    test_is_disjoint()
    test_most_frequent_value_or_values()
    test_key_is_in_both_dictionaries()
    test_word_frequencies()
    print("All tests passed!")
