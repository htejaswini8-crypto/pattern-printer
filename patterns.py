def generate_pattern(pattern_type, size, symbol='*'):
    result = []
    size = int(size)
    
    if pattern_type == 'pyramid':
        for i in range(1, size + 1):
            line = ' ' * (size - i) + (symbol + ' ') * i
            result.append(line.rstrip())
            
    elif pattern_type == 'reverse_pyramid':
        for i in range(size, 0, -1):
            line = ' ' * (size - i) + (symbol + ' ') * i
            result.append(line.rstrip())
            
    elif pattern_type == 'diamond':
        # Upper part
        for i in range(1, size + 1):
            line = ' ' * (size - i) + (symbol + ' ') * i
            result.append(line.rstrip())
        # Lower part
        for i in range(size - 1, 0, -1):
            line = ' ' * (size - i) + (symbol + ' ') * i
            result.append(line.rstrip())
            
    elif pattern_type == 'right_triangle':
        for i in range(1, size + 1):
            line = (symbol + ' ') * i
            result.append(line.rstrip())
            
    elif pattern_type == 'square':
        for i in range(size):
            line = (symbol + ' ') * size
            result.append(line.rstrip())
            
    elif pattern_type == 'hollow_square':
        for i in range(size):
            if i == 0 or i == size - 1:
                line = (symbol + ' ') * size
            else:
                line = symbol + ' ' + '  ' * (size - 2) + symbol
            result.append(line.rstrip())
            
    else:
        return ["Invalid pattern type"]
        
    return result
