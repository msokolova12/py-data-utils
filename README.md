py-data-utils
=============

Small Python 2.7 helpers I use in lab scripts:
CSV in/out, JSON in/out, pluck/group_by. No
dependencies. Written for webpanel-era data dumps.

Usage
-----

    from csv_read import read_rows, group_by
    rows = read_rows("dump.csv")
    by_site = group_by(rows, "site")

Requirements: Python 2.7 (unicode handling is py2-era).
