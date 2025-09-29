def formatter(record, colors,):
    formatted = str(record.get('time')) + chr(32) + colors(record.get('level')) + chr(32) + record.get('name') + chr(32) + record.get('message') + chr(10)
    return formatted