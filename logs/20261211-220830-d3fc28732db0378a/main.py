def sum_scores_by_course(records):
    d = {}
    for course, score in record:
      if course in d:
          d[course] += score
      else:
          d[course] = score
    return d