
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


#We are carrying out variable elimination and we need to eliminate 3 variables (E,A,M) in order to get P(B|J=+j)

#First lets eliminate E and E is in P(E) and P(A|B,E)
# P(A|B) = SUM over E ( P(E=TRUE)P(A|B, E=TRUE) + P(E=FALSE)P(A|B,E=FALSE))

P_A_Given_B = {}

for B in [True, False]:
    for A in {True, False}:

        prob = P_E[True]*P_A[(B,True)][A] +  P_E[False]*P_A[(B,False)][A]

        P_A_Given_B[(B,A)] = prob 


#Second lets eliminate A and A is in P(A|B), P(M|A), P(J=+j|A)
# P(B,M| J=+j) = SUM over A ( P(A=+a|B)P(J=j+|A=+a)P(M|A=+a) + P(A=-a|B)P(J=j+|A=-a)P(M|A=-a))

P_B_and_M_given_J = {}

for B in [True, False]:
    for M in [True, False]:
        prob = P_A_Given_B[(B,True)] * P_J[True][True] * P_M[True][M] + P_A_Given_B[(B,False)] * P_J[False][True] * P_M[False][M]

        P_B_and_M_given_J[(B,M)] = prob

    

#Third and last lets eliminate M and M is in  P(B,M| J=+j)
# P(B|J=+j) = SUM over P(B,M|J=+j)

P_B_given_J = {}

for B in [True, False]:
    prob = P_B_and_M_given_J[(B,True)] +  P_B_and_M_given_J[(B, False)]

    P_B_given_J[B] = prob
#Normalize since values dont add to 1
# P(B|J=+j) = (P(B)P(B|J=+j)) / SUM (P(B)P(B|J=+j)

answer = {
    True: (P_B[True] * P_B_given_J[True])/ ( P_B[True] * P_B_given_J[True] + P_B[False] * P_B_given_J[False] ),
    False: (P_B[False] * P_B_given_J[False]) / ( P_B[True] * P_B_given_J[True] + P_B[False] * P_B_given_J[False] )

}

print(answer)


#Print the final answer P(B|J=+j)

print("The final answer for P(B|J=+j)")

print("B = True:", answer[True])
print("B = False:", answer[False])

