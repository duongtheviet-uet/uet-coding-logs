def sum_scores_by_course(records):
    d = {}
    for course, score in records:
        if course not in d:
            d[course] = 0
        d[course] = d[course] + score
    return d