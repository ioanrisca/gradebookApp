def _compare(obj1, obj2, key=None, reverse=False):
    """
    Compares two elements according to an optional key function and sort direction.
    :param obj1: object, first element
    :param obj2: object, second element
    :param key: callable or None, optional function extracting a comparison key
    :param reverse: bool, True for descending (>), False for ascending (<)
    :return: bool, True if obj1 should precede obj2 strictly
    """
    x = obj1 if key is None else key(obj1)
    y = obj2 if key is None else key(obj2)
    return x > y if reverse else x < y


def _get_limit(items, key=None, reverse=False):
    """
    Finds the extreme element (minimum or maximum) in a non-empty list.
    :param items: list, non-empty list of elements
    :param key: callable or None, optional key extraction function
    :param reverse: bool, True to find maximum, False to find minimum
    :return: object, the extreme element found
    """
    limit = items[0]
    for element in items[1:]:
        if _compare(element, limit, key, reverse):
            limit = element
    return limit


def _merge(left, right, key=None, reverse=False):
    """
    Merges two sorted lists into a single stably sorted list.
    :param left: list, first sorted sublist
    :param right: list, second sorted sublist
    :param key: callable or None, optional key extraction function
    :param reverse: bool, sort direction flag
    :return: list, merged sorted list
    """
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if not _compare(right[j], left[i], key, reverse):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def mergesort(items, key=None, reverse=False):
    """
    Sorts a list using the Merge Sort algorithm.
    :param items: list, elements to sort
    :param key: callable or None, optional function extracting a comparison key
    :param reverse: bool, True for descending order, False for ascending
    :return: list, a new sorted list
    """
    if len(items) <= 1:
        return list(items)
    mid = len(items) // 2
    left = mergesort(items[:mid], key, reverse)
    right = mergesort(items[mid:], key, reverse)
    return _merge(left, right, key, reverse)


def bingosort(items, key=None, reverse=False):
    """
    Sorts a list using the Bingo Sort algorithm.
    :param items: list, elements to sort
    :param key: callable or None, optional function extracting a comparison key
    :param reverse: bool, True for descending order, False for ascending
    :return: list, a new sorted list
    """
    result = list(items)
    if len(result) <= 1:
        return result

    n = len(result)
    key_fn = (lambda x: x) if key is None else key
    bingo = _get_limit(result, key, reverse)
    end_limit = _get_limit(result, key, not reverse)
    next_pos = 0

    while next_pos < n:
        next_bingo = end_limit
        bingo_key = key_fn(bingo)
        for i in range(next_pos, n):
            if key_fn(result[i]) == bingo_key:
                result[i], result[next_pos] = result[next_pos], result[i]
                next_pos += 1
            elif _compare(result[i], next_bingo, key, reverse):
                next_bingo = result[i]

        if key_fn(next_bingo) == key_fn(end_limit):
            break
        bingo = next_bingo

    return result