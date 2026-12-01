def load_instructions(path): 
    instructions = []
    with open(path, "r") as f:
        for line in f: 
            line = line.strip()
            instructions.append(line)
        return instructions

instructions = load_instructions("input.txt")

def execution():
    # python array then use r = a - n * q (a mod n)   
