for hod in range(100, 1000):
    mat = hod * 3
    if mat >= 1000:
        break

    h = hod // 100
    o = (hod // 10) % 10
    d = hod % 10

    m = mat // 100
    a = (mat // 10) % 10
    t = mat % 10

    if len({h, o, d, m, a, t}) == 6:
        print(f"{hod}+{hod}+{hod}={mat}")
