import math

def calculate_disk_blocks(
    size_bytes,
    block_size=4096
):
    """
    Tính số block bộ nhớ tiêu thụ
    """

    return math.ceil(
        size_bytes / block_size
    )