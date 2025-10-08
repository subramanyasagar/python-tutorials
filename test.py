def simulate(entries, s):
    """
    :param entries: (list(int)) The numerical record files
    :returns: (list(int)) The record files after running the malware
    """
    # Write your code here
    for i in range(s):
        entries[i] = -1

    for i in range(len(entries) - 1, len(entries)-1-s, -1):
        entries[i] = -1

    #print(entries)    
    return entries



records = [ 4, 1, 3, 5, 4, 7, 9 ]
#print(len(records))
print(simulate(records, 3))

records = [ 7, 6, 9, 1, 8, 3, 2 ]
print(simulate(records, 2))