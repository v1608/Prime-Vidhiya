def paginate(page,limit):
    offset = (page - 1) * limit
    return offset