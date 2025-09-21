år = int(input())
antall_100isk_år = år - 2020
if (antall_100isk_år < 0):
    antall_100isk_år = 0
print((antall_100isk_år * 100) + 1000)