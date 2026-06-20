import numpy as np
import matplotlib.pyplot as plt
import random
import statistics
# defining the distributions for no risk, low, and high risk options
# the distribution represents the return on an arbitrary stock
distribution_options = {"L":{"mean":1,"std":1}, 
                        "M":{"mean":2,"std":4},
                        "H":{"mean":4,"std":10}
                        }
#picking a random reward from the distribution
def getReward(option):
    dist = distribution_options[option]
    reward = np.random.normal(dist["mean"], dist["std"])
    return round(reward,2)
#visual representation of the spread in rewards  
def showSpread():
    import matplotlib.pyplot as plt
    rewardsL = []
    rewardsM = []   
    rewardsH = []
    for i in range(100):
        rewardsL.append(getReward("L"))
        rewardsM.append(getReward("M"))
        rewardsH.append(getReward("H"))
    plt.scatter(range(1,101), rewardsL, color = "green")
    plt.axhline(y = 0.5, color = "green", linestyle = "-", label = "mean(L)")
    plt.scatter(range(1,101), rewardsM, color = "yellow")
    plt.axhline(y = 2, color = "yellow", linestyle = "-", label = "mean(M)")
    plt.scatter(range(1,101), rewardsH, color = "red")
    plt.axhline(y = 4, color = "red", linestyle = "-", label = "mean(H)") 
    plt.xlabel("Iteration")
    plt.ylabel("Reward")
    plt.title("Rewards(L, M, H)")
    plt.show()
#to count how many times epsilon greedy picked L, M or H
L, M, H = 0, 0, 0
#the MC engine
def runMcEngine(option, n, show_graph):
    startWealthL, startWealthM, startWealthH, startWealthR, startWealthG, startWealthE = 100, 100, 100, 100, 100, 100
    wealthSeriesL, wealthSeriesM, wealthSeriesH, wealthSeriesR, wealthSeriesG, wealthSeriesE = [100], [100], [100], [100], [100], [100]
    print(f"Option: {option}; Runs: {n}")   
    if option == "L": # low risk low reward policy
        for i in range(n):
            startWealthL += getReward("L")
            wealthSeriesL.append(startWealthL)
        startWealthL = round(startWealthL, 2)
        print(f"Final wealth for a low risk low reward policy (L) = {startWealthL}")
        if show_graph:
            plt.plot(range(n+1), wealthSeriesL, color = "black")
            plt.title("Wealth over time with a low risk low reward policy")
            plt.xlabel("Timeline (single arbitrary units) ->")
            plt.ylabel("Wealth (arbitrary units) ->")
            plt.show()
        return startWealthL
    elif option == "M": # medium risk medium reward policy
        for i in range(n):
            startWealthM += getReward("M")
            wealthSeriesM.append(startWealthM)
        startWealthM = round(startWealthM, 2)
        print(f"Final wealth for a medium risk medium reward policy (M) = {startWealthM}")
        if show_graph:
            plt.plot(range(n+1), wealthSeriesM, color = "black")
            plt.title("Wealth over time with a medium risk medium reward policy")
            plt.xlabel("Timeline (single arbitrary units) ->")
            plt.ylabel("Wealth (arbitrary units) ->")
            plt.show()
        return startWealthM
    elif option == "H": # high risk high reward policy
        for i in range(n):
            startWealthH += getReward("H")
            wealthSeriesH.append(startWealthH)
        startWealthH = round(startWealthH, 2)
        print(f"Final wealth for a high risk high reward policy (H) = {startWealthH}")
        if show_graph:
            plt.plot(range(n+1), wealthSeriesH, color = "black")
            plt.title("Wealth over time with a high risk high reward policy")
            plt.xlabel("Timeline (single arbitrary units) ->")
            plt.ylabel("Wealth (arbitrary units) ->")
            plt.show()
        return startWealthH
    elif option == "R": # random choice (A, B, C) policy
        for i in range(n):
            letter = random.choice("LMH")
            startWealthR += getReward(letter)
            wealthSeriesR.append(startWealthR)
        startWealthR = round(startWealthR, 2)
        print(f"Final wealth for a random choice policy (R) = {startWealthR}")
        if show_graph:
            plt.plot(range(n+1), wealthSeriesR, color = "black")
            plt.title("Wealth over time with a random choice policy")
            plt.xlabel("Timeline (single arbitrary units) ->")
            plt.ylabel("Wealth (arbitrary units) ->")
            plt.show()
        return startWealthR
    elif option == "G" or option == "E": # greedy policy or epsilon greedy policy
        #choice = [L, M, H]
        total = [0, 0, 0]
        freq = [0, 0, 0]
        avg = [0, 0, 0]
        #manually selecting all 3 options for the first 3 iterations
        #manually selecting option L - low risk low reward policy
        temp = getReward("L")
        total[0] += temp
        freq[0] += 1
        avg[0] = round(total[0], 2)
        startWealthG += temp
        wealthSeriesG.append(startWealthG)
        wealthSeriesE.append(startWealthG)
        #manually selecting option M - medium risk medium reward policy
        temp = getReward("M")
        total[1] += temp
        freq[1] += 1
        avg[1] = round(total[1], 2)
        startWealthG += temp
        wealthSeriesG.append(startWealthG)
        wealthSeriesE.append(startWealthG)
        #manually selecting option H - high risk high reward policy
        temp = getReward("H")
        total[2] += temp
        freq[2] += 1
        avg[2] = round(total[2], 2)
        startWealthG += temp
        wealthSeriesG.append(startWealthG)
        wealthSeriesE.append(startWealthG)
        #the rest of the iterations for the greedy policy:
        if option == "G":    
            for i in range(3,n):
                L, M, H = 0, 0, 0
                if avg.index(max(avg)) == 0: #current best option = L
                    temp = getReward("L")
                    total[0] += temp
                    freq[0] += 1
                    avg[0] = round((total[0]/freq[0]), 2)
                    L += 1
                elif avg.index(max(avg)) == 1: #current best option = M
                    temp = getReward("M")
                    total[1] += temp
                    freq[1] += 1
                    avg[1] = round((total[1]/freq[1]), 2)
                    M += 1
                elif avg.index(max(avg)) == 2: #current best option = H
                    temp = getReward("H")
                    total[2] += temp
                    freq[2] += 1
                    avg[2] = round((total[2]/freq[2]), 2)
                    H += 1
                startWealthG += temp
                wealthSeriesG.append(startWealthG)
            startWealthG = round(startWealthG, 2)
            print(f"Final wealth for a greedy policy (G) = {startWealthG}")
            if show_graph:
                plt.plot(range(n+1), wealthSeriesG, color = "black")
                plt.title("Wealth over time with a greedy policy")
                plt.xlabel("Timeline (single arbitrary units) ->")
                plt.ylabel("Wealth (arbitrary units) ->")
                plt.show()
            return startWealthG, L, M, H
        else:
            L, M, H = 0, 0, 0
            for i in range(3,n):
                epsilon = 0.2*(0.995**(i-3)) #epsilon decay f(t) -> 20(0.995^(t-3))
                x = random.uniform(0,1)
                if x < epsilon:
                    letter = random.choice("LMH")
                    if letter == "L":
                        temp = getReward("L")
                        total[0] += temp
                        freq[0] += 1
                        avg[0] = round((total[0]/freq[0]), 2)
                    elif letter == "M":
                        temp = getReward("M")
                        total[1] += temp
                        freq[1] += 1
                        avg[1] = round((total[1]/freq[1]), 2)
                    else:
                        temp = getReward("H")
                        total[2] += temp
                        freq[2] += 1
                        avg[2] = round((total[2]/freq[2]), 2)
                    wealthSeriesE.append(startWealthE)
                else:
                    if avg.index(max(avg)) == 0: #current best option = L
                        temp = getReward("L")
                        total[0] += temp
                        freq[0] += 1
                        avg[0] = round((total[0]/freq[0]), 2)
                        L += 1
                    elif avg.index(max(avg)) == 1: #current best option = M
                        temp = getReward("M")
                        total[1] += temp
                        freq[1] += 1
                        avg[1] = round((total[1]/freq[1]), 2)
                        M += 1
                    elif avg.index(max(avg)) == 2: #current best option = H
                        temp = getReward("H")
                        total[2] += temp
                        freq[2] += 1
                        avg[2] = round((total[2]/freq[2]), 2)
                        H += 1                  
                    startWealthE += temp
                    wealthSeriesE.append(startWealthE)
            startWealthE = round(startWealthE, 2)
            print(f"Final wealth for an Epsilon greedy policy (E) = {startWealthE}")
            if show_graph:
                plt.plot(range(n+1), wealthSeriesE, color = "black")
                plt.title("Wealth over time with an Epsilon greedy policy")
                plt.xlabel("Timeline (single arbitrary units) ->")
                plt.ylabel("Wealth (arbitrary units) ->")
                plt.show()
            return startWealthE, L, M, H
    elif option == "A":
        for i in range(n):
            startWealthL += getReward("L")
            wealthSeriesL.append(startWealthL)
            startWealthM += getReward("M")
            wealthSeriesM.append(startWealthM)
            startWealthH += getReward("H")
            wealthSeriesH.append(startWealthH)
            letter = random.choice("LMH")
            startWealthR += getReward(letter)
            wealthSeriesR.append(startWealthR)
        #choice = [L, M, H], greedy and epsilon greedy
        total = [0, 0, 0]
        freq = [0, 0, 0]
        avg = [0, 0, 0]
        #manually selecting all 3 options for the first 3 iterations
        #manually selecting option L - low risk low reward policy
        temp = getReward("L")
        total[0] += temp
        freq[0] += 1
        avg[0] = round(total[0], 2)
        startWealthG += temp
        wealthSeriesG.append(startWealthG)
        wealthSeriesE.append(startWealthG)
        #manually selecting option M - medium risk medium reward policy
        temp = getReward("M")
        total[1] += temp
        freq[1] += 1
        avg[1] = round(total[1], 2)
        startWealthG += temp
        wealthSeriesG.append(startWealthG)
        wealthSeriesE.append(startWealthG)
        #manually selecting option H - high risk high reward policy
        temp = getReward("H")
        total[2] += temp
        freq[2] += 1
        avg[2] = round(total[2], 2)
        startWealthG += temp
        wealthSeriesG.append(startWealthG)
        wealthSeriesE.append(startWealthG)
        for i in range(3,n):
            if avg.index(max(avg)) == 0: #current best option = L
                temp = getReward("L")
                total[0] += temp
                freq[0] += 1
                avg[0] = round((total[0]/freq[0]), 2)
            elif avg.index(max(avg)) == 1: #current best option = M
                temp = getReward("M")
                total[1] += temp
                freq[1] += 1
                avg[1] = round((total[1]/freq[1]), 2)
            elif avg.index(max(avg)) == 2: #current best option = H
                temp = getReward("H")
                total[2] += temp
                freq[2] += 1
                avg[2] = round((total[2]/freq[2]), 2)
            startWealthG += temp
            wealthSeriesG.append(startWealthG)
            epsilon = 0.2*(0.995**(i-3)) #epsilon decay f(t) -> 20(0.995^(t-3))
            x = random.uniform(0,1)
            if x < epsilon:
                letter = random.choice("LMH")
                if letter == "L":
                    temp = getReward("L")
                    total[0] += temp
                    freq[0] += 1
                    avg[0] = round((total[0]/freq[0]), 2)
                elif letter == "M":
                    temp = getReward("M")
                    total[1] += temp
                    freq[1] += 1
                    avg[1] = round((total[1]/freq[1]), 2)
                else:
                    temp = getReward("H")
                    total[2] += temp
                    freq[2] += 1
                    avg[2] = round((total[2]/freq[2]), 2)
                startWealthE += temp
                wealthSeriesE.append(startWealthE)
            else:
                if avg.index(max(avg)) == 0: #current best option = L
                    temp = getReward("L")
                    total[0] += temp
                    freq[0] += 1
                    avg[0] = round((total[0]/freq[0]), 2)
                elif avg.index(max(avg)) == 1: #current best option = M
                    temp = getReward("M")
                    total[1] += temp
                    freq[1] += 1
                    avg[1] = round((total[1]/freq[1]), 2)
                elif avg.index(max(avg)) == 2: #current best option = H
                    temp = getReward("H")
                    total[2] += temp
                    freq[2] += 1
                    avg[2] = round((total[2]/freq[2]), 2)
                startWealthE += temp
                wealthSeriesE.append(startWealthE)
        if show_graph:
            startWealthL = round(startWealthL, 2)
            plt.plot(range(n+1), wealthSeriesL, color = "green") 
            startWealthM = round(startWealthM, 2)
            plt.plot(range(n+1), wealthSeriesM, color = "yellow")
            startWealthH = round(startWealthH, 2)
            plt.plot(range(n+1), wealthSeriesH, color = "red")
            startWealthR = round(startWealthR, 2)
            plt.plot(range(n+1), wealthSeriesR, color = "blue")
            startWealthE = round(startWealthE, 2)
            plt.plot(range(n+1), wealthSeriesE, color = "orange")
            startWealthG = round(startWealthG, 2)
            plt.plot(range(n+1), wealthSeriesG, color = "pink")
            plt.xlabel("Timeline (single arbitrary units) ->")
            plt.ylabel("Wealth (arbitrary units) ->")
            plt.show()
        return startWealthL, startWealthM, startWealthH, startWealthR, startWealthG, startWealthE
#benchmark the policies
def runMcBenchmark(policy):
    results = []
    TTL, TTM, TTH = 0, 0, 0
    for i in range(10000):
        print(f"Run: {i+1}/10000")
        result, TL, TM, TH = runMcEngine(policy, 10000, False)
        results.append(result)
        TTL += TL
        TTM += TM 
        TTH += TH
    print(f"Mean final wealth = {round(statistics.mean(results), 3)}")
    print(f"Maximum final wealth = {round(max(results), 3)}")
    print(f"Minimum final wealth = {round(min(results), 3)}")
    print(f"Std dev = {round(statistics.stdev(results), 3)}")
    print(f"mean no. of times L was picked per run: {TTL/100000}")
    print(f"mean no. of times M was picked per run: {TTM/100000}")
    print(f"mean no. of times H was picked per run: {TTH/100000}")

runMcEngine("A", 100, True)