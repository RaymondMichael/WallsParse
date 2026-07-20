#! /usr/bin/python3
import sys

verbose = False

def match_bs_lruds_at_from(data):
    if (len(data) < 6):
        return False
    if (data[0][0] != data[5][1]) or (data[0][1] != data[5][0]):
        return False
    if (data[0][1] != data[1][0] or data[0][1] != data[2][0] or
        data[0][1] != data[3][0] or data[0][1] != data[4][0]):
        return False
    return True

def bs_lruds_at_from(data):
    pt0 = data[0][0]
    pt1 = data[0][1]
    lruds = []
    for i in range(4):
        lruds.append(data[i + 1][2])

    print("{}\t{}\t{}\t{}/{}\t{}/{}\t*{} {} {} {}*".
          format(pt0, pt1, data[5][2], data[5][3], data[0][3],
          data[5][4], data[0][4], lruds[1], lruds[0], lruds[2],
          lruds[3]))

def match_tight_bs_lruds_at_to(data):
    if (len(data) < 6):
        return False
    if (data[0][0] != data[1][1]) or (data[0][1] != data[1][0]):
        return False
    if (data[0][0] != data[2][0] or data[0][0] != data[3][0] or
        data[0][0] != data[4][0] or data[0][0] != data[5][0]):
        return False
    if ((data[0][0] + "-0") != data[2][1]):
        return False
    return True

def tight_bs_lruds_at_to(data):
    pt1 = data[0][0]
    pt0 = data[0][1]
    lruds = []
    for i in range(4):
        lruds.append(data[i + 2][2])

    print("{}\t{}\t{}\t{}/{}\t{}/{}\t*{} {} {} {}*".
          format(pt0, pt1, data[1][2], data[1][3], data[0][3],
          data[1][4], data[0][4], lruds[0], lruds[1], lruds[2],
          lruds[3]))

def match_bs_lruds_at_to(data):
    if (len(data) < 6):
        return False
    if (data[0][0] != data[5][1]) or (data[0][1] != data[5][0]):
        return False
    if (data[0][0] != data[1][0] or data[0][0] != data[2][0] or
        data[0][0] != data[3][0] or data[0][0] != data[4][0]):
        return False
    return True

def bs_lruds_at_to(data):
    pt0 = data[5][0]
    pt1 = data[5][1]
    lruds = []
    for i in range(4):
        lruds.append(data[i + 1][2])

    print("{}\t{}\t{}\t{}/{}\t{}/{}\t*{} {} {} {}*".
          format(pt0, pt1, data[5][2], data[5][3], data[0][3],
          data[5][4], data[0][4], lruds[0], lruds[1], lruds[2],
          lruds[3]))

def match_fs_lruds_at_to(data):
    if (len(data) < 5):
        return False
    if (data[4][1] != data[0][0] or data[4][1] != data[1][0] or
        data[4][1] != data[2][0] or data[4][1] != data[3][0]):
        return False
    if ((data[0][0] + "-0") != data[0][1] or (data[1][0] + "-1") != data[1][1] or
        (data[2][0] + "-2") != data[2][1] or (data[3][0] + "-3") != data[3][1]):
        return False
    return True

def fs_lruds_at_to(data):
    pt0 = data[4][0]
    pt1 = data[4][1]
    lruds = []
    for i in range(4):
        lruds.append(data[i][2])

    print("{}\t{}\t{}\t{}/--\t{}/--\t*{} {} {} {}*".
           format(pt0, pt1, data[4][2], data[4][3], data[4][4],
           lruds[0], lruds[1], lruds[2], lruds[3]))

def match_prefix_fs_lruds_at_to(data):
    if (len(data) < 5):
        return False
    if (data[1][0] != data[0][1] or data[2][0] != data[0][1] or
        data[3][0] != data[0][1] or data[4][0] != data[0][1]):
        return False
    if ((data[1][0] + "-0") != data[1][1] or (data[2][0] + "-1") != data[2][1] or
        (data[3][0] + "-2") != data[3][1] or (data[4][0] + "-3") != data[4][1]):
        return False
    return True

def prefix_fs_lruds_at_to(data):
    pt0 = data[0][0]
    pt1 = data[0][1]
    lruds = []
    for i in range(4):
        lruds.append(data[1 + i][2])

    print("{}\t{}\t{}\t{}/--\t{}/--\t*{} {} {} {}*".
           format(pt0, pt1, data[0][2], data[0][3], data[0][4],
           lruds[0], lruds[1], lruds[2], lruds[3]))

def match_fs_lruds_at_from(data):
    if (len(data) < 5):
        return False
    if (data[4][0] != data[0][0] or data[4][0] != data[1][0] or
        data[4][0] != data[2][0] or data[4][0] != data[3][0]):
        return False
    if ((data[0][0] + "-0") != data[0][1] or (data[1][0] + "-1") != data[1][1] or
        (data[2][0] + "-2") != data[2][1] or (data[3][0] + "-3") != data[3][1]):
        return False
    return True

def fs_lruds_at_from(data):
    pt1 = data[4][0]
    pt0 = data[4][1]
    lruds = []
    for i in range(4):
        lruds.append(data[i][2])

    print("{}\t{}\t{}\t{}/--\t{}/--\t*{} {} {} {}*".
           format(pt0, pt1, data[4][2], data[4][3], data[4][4],
           lruds[0], lruds[1], lruds[2], lruds[3]))

def compute_lrud_from_splays(splays, foresight_az):
    left_az = (foresight_az - 90) % 360
    right_az = (foresight_az + 90) % 360
    L, R, U, D = '0.00', '0.00', '0.00', '0.00'
    for splay in splays:
        dist = splay[2]
        az = float(splay[3])
        inc = float(splay[4])
        if abs(inc - 90.0) < 1.0:
            U = dist
        elif abs(inc + 90.0) < 1.0:
            D = dist
        else:
            diff_left = abs(((az - left_az) + 180) % 360 - 180)
            diff_right = abs(((az - right_az) + 180) % 360 - 180)
            if diff_left <= diff_right:
                L = dist
            else:
                R = dist
    return L, R, U, D

def match_bs_nlruds_at_to(data, count):
    if (len(data) < (count + 2)):
        return False
    back_idx = count + 1
    if (data[0][0] != data[back_idx][1]) or (data[0][1] != data[back_idx][0]):
        return False
    target = data[0][0]
    for i in range(count):
        if data[i + 1][0] != target:
            return False
        if data[i + 1][1] != target + '-' + str(i):
            return False
    return True

def bs_nlruds_at_to(data, count):
    back_idx = count + 1
    pt0 = data[back_idx][0]
    pt1 = data[back_idx][1]
    foresight_az = float(data[back_idx][3])
    L, R, U, D = compute_lrud_from_splays(data[1:1 + count], foresight_az)

    print("{}\t{}\t{}\t{}/{}\t{}/{}\t*{} {} {} {}*".
          format(pt0, pt1, data[back_idx][2], data[back_idx][3], data[0][3],
          data[back_idx][4], data[0][4], L, R, U, D))

def match_bs_no_lruds(data):
    if (len(data) < 2):
        return False
    if (data[0][0] == data[1][1] and data[0][1] == data[1][0]):
        return True
    return False

def bs_no_lruds(data):
    pt0 = data[1][0]
    pt1 = data[1][1]

    print("{}\t{}\t{}\t{}/{}\t{}/{}\t*-- -- -- --*".
          format(pt0, pt1, data[1][2], data[1][3], data[0][3], data[1][4],
                 data[0][4]))

def find_count_nlruds(match_fn, data, max_count=4):
    for count in range(max_count, 0, -1):
        if match_fn(data, count):
            return count
    return 0

def match_fs_nlruds_at_to(data, count):
    if len(data) < count + 1:
        return False
    shot_idx = count
    target = data[0][0]
    if data[shot_idx][1] != target:
        return False
    for i in range(count):
        if data[i][0] != target:
            return False
        if data[i][1] != target + '-' + str(i):
            return False
    return True

def fs_nlruds_at_to(data, count):
    shot_idx = count
    pt0 = data[shot_idx][0]
    pt1 = data[shot_idx][1]
    foresight_az = float(data[shot_idx][3])
    L, R, U, D = compute_lrud_from_splays(data[0:count], foresight_az)

    print("{}\t{}\t{}\t{}/--\t{}/--\t*{} {} {} {}*".
           format(pt0, pt1, data[shot_idx][2], data[shot_idx][3], data[shot_idx][4],
           L, R, U, D))

def match_splay(data):
    pt0 = data[0][0]
    pt1 = data[0][1]
    if (pt1.startswith(pt0) != True):
        return False
    tmp = pt0 + "-"
    if (pt1.startswith(tmp)):
        return True
    return False

def splay(data):
    pt0 = data[0][0]
    pt1 = data[0][1]
    dist = data[0][2]
    az = data[0][3]
    inc = data[0][4]

    print("{}\t{}\t{}\t{}/--\t{}/--\t*-- -- -- --* #seg /X".
        format(pt0, pt1, dist, az, inc))

def fs_no_lruds(data):
    pt0 = data[0][0]
    pt1 = data[0][1]

    print("{}\t{}\t{}\t{}/--\t{}/--\t*-- -- -- --*".
          format(pt0, pt1, data[0][2], data[0][3], data[0][4]))

in_file = open(sys.argv[1], 'r')
in_rows = in_file.readlines()
data_start = 0

for line,row in enumerate(in_rows):
    if row.startswith(';'):
        print(row.rstrip())
        continue
    elif row.startswith('#'):
        print(row.rstrip())
        continue
    data_start = line
    break

data = [row.split() for row in in_rows[data_start:]]
major_row = 0

while major_row < len(data):
    if (match_bs_lruds_at_to(data[major_row:])):
        if verbose:
            print("match_bs_lruds_at_to")
        bs_lruds_at_to(data[major_row:])
        major_row = major_row + 6
    elif (match_tight_bs_lruds_at_to(data[major_row:])):
        if verbose:
            print("match_tight_bs_lruds_at_to")
        tight_bs_lruds_at_to(data[major_row:])
        major_row = major_row + 6
    elif (match_bs_lruds_at_from(data[major_row:])):
        if verbose:
            print("match_bs_lruds_at_from")
        bs_lruds_at_from(data[major_row:])
        major_row = major_row + 6
    elif (n := find_count_nlruds(match_bs_nlruds_at_to, data[major_row:])):
        if verbose:
            print("match_bs_nlruds_at_to({})".format(n))
        bs_nlruds_at_to(data[major_row:], n)
        major_row = major_row + n + 2
    elif (match_fs_lruds_at_to(data[major_row:])):
        if verbose:
            print("match_fs_lruds_at_to")
        fs_lruds_at_to(data[major_row:])
        major_row = major_row + 5
    elif (match_prefix_fs_lruds_at_to(data[major_row:])):
        if verbose:
            print("match_prefix_fs_lruds_at_to")
        prefix_fs_lruds_at_to(data[major_row:])
        major_row = major_row + 5
    elif (match_fs_lruds_at_from(data[major_row:])):
        if verbose:
            print("match_fs_lruds_at_from")
        fs_lruds_at_from(data[major_row:])
        major_row = major_row + 5
    elif (n := find_count_nlruds(match_fs_nlruds_at_to, data[major_row:])):
        if verbose:
            print("match_fs_nlruds_at_to({})".format(n))
        fs_nlruds_at_to(data[major_row:], n)
        major_row = major_row + n + 1
    elif (match_bs_no_lruds(data[major_row:])):
        if verbose:
            print("match_bs_no_lruds")
        bs_no_lruds(data[major_row:])
        major_row = major_row + 2
    elif (match_splay(data[major_row:])):
        if verbose:
            print("match_splay")
        splay(data[major_row:])
        major_row = major_row + 1
    else:
        if verbose:
            print("fs_no_lruds")
        fs_no_lruds(data[major_row:])
        major_row = major_row + 1
