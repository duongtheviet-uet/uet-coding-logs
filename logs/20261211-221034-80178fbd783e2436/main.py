def sum_scores_by_course(records):
    d = {}
    for i in records:
        course = i[0]
        score = i[1]
        if course not in d:
            d[course] = 0
        d[course] += score
    return d