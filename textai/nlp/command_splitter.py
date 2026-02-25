def split_commands(text):
    separators = [" lalu ", " kemudian ", " dan "]
    commands = [text]

    for sep in separators:
        temp = []
        for c in commands:
            temp.extend(c.split(sep))
        commands = temp

    return [c.strip() for c in commands if c.strip()]
