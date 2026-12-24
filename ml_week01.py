# # def count_passes(scores):
# #     total = 0
# #     for s in scores:
# #      if s >= 50:
# #        total+=1
# #     return total
# #
# #
# # print(count_passes([]))
# def sum_passes(scores):
#     total=0
#
#     for score in scores:
#       if score>=50:
#         total+=score
#     return total
# print(sum_passes([40, 75, 50, 90]))
# print(sum_passes([10,20]))
# print(sum_passes([]))
from itertools import count


#
# def highest_score(scores):
#     best = None
#     for score in scores:
#         if (best is None) or score > best:
#             best = score
#     return best
#
# print(highest_score([40, 75, 50, 90]))   # 90
# print(highest_score([ -5,-2]))           # -2
# print(highest_score([]))  # None
# #
# # print(highest_score([90, 40, 75]))
#
#
# # def lowest_passing(scores):
# #     best = None
# #     for score in scores :
# #         if score >= 50:
# #          if best is None or score < best :
# #             best = score
# #     return best
# # print(lowest_passing([40, 75, 50, 90]))
# # print(lowest_passing([90, 75]))
# # print(lowest_passing([10, 20]))
# # print(lowest_passing([]))
#
# #variables I'll track and their starting values:
# #pass_count starts at 0
# # max_score starts at 0
# # sum_score starts at 0
# # total_count starts at 0
#
# def score_report(scores):
#     pass_count = 0
#
#     for score in scores:
#         if score >= 50:
#             pass_count += 1
#
#     return pass_count
#
# print(score_report([40, 75, 50, 85]))   # expected 3
# print(score_report([10, 20]))           # expected 0
# print(score_report([]))
# # expected 0
def describe(temps):
    count = 0
    total = 0
    best = None
    for temp in temps:
        total += temp
        count += 1
        if best is None or temp < best:
            best = temp
    if count == 0:
        return 0, None, None
    average = total / count
    return count, average, best

def total_above(nums, limit):
    total = 0
    for n in nums:
        if n>limit:
            total += n
    return total

print(total_above([3, 10, 7, 1], 5))  # expect 17
print(total_above([], 5))             # what do you expect?



print(describe([31, 27, 29]))
print(describe([]))

def longest_word(words):
    if len(words) == 0:
        return None
    best = words[0]
    for word in words:
        if len(word) > len(best):
           best = word
    return best
print(longest_word(["ml", "data", "code"]))  # expect data
print(longest_word([]))                      # expect None
print(longest_word(["python"]))
