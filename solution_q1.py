# Data from the document
P_B = { True: 0.001, False: 0.999}

P_E = {True: 0.002, False: 0.998}

# P(A|B,E)
P_A = {
    (True, True): {
        True: 0.95,
        False: 0.05
    },
    (True, False): {
        True: 0.94,
        False: 0.06
    },
    (False, True): {
        True: 0.29,
        False: 0.71
    },
    (False, False): {
        True: 0.001,
        False: 0.999
    }
}

# P(J | A)
P_J = {
    True: {
        True: 0.90,
        False: 0.10
    },
    False: {
        True: 0.05,
        False: 0.95
    }
}

# P(M | A)
P_M = {
    True: {
        True: 0.70,
        False: 0.30
    },
    False: {
        True: 0.01,
        False: 0.99
    }
}
