def sum_scores_by_course(records):
    d = {}
    for course, score in records:
        if course in d:
            d[course] = d[course] + score
        else:
            d[course] = score
    return d