"""Arithmetic on public aggregate results. No model outputs or code downloaded.

AgentBlackBox Table 3 and Appendix F.1, https://arxiv.org/html/2612.13437v1
Cross-environment scores Table 3, https://arxiv.org/html/2603.12011v1
See repair-evidence.md and curriculum-evidence.md for qualifications.
"""
from statistics import mean

# Change in hundredths of a point vs the corresponding base in Table 3.
# Row = training source, column = target. Use the displayed cells, not the delta column.
NAMES = ("WebShop","SearchQA","TextCraft","AlfWorld","BabyAI")
THREE = [[7256,218,400,987,908],
         [767,1812,825,-106,389],
         [-84,-150,5938,-219,190],
         [656,-16,1038,7862,285],
         [1306,-103,225,-869,2472]]
SEVEN = [[5791,209,712,-243,1221],
         [1848,1493,162,-981,1333],
         [971,100,4725,494,1095],
         [572,-160,250,6544,591],
         [-1834,-178,562,157,2179]]


def rank_two(first, mrr_thousandths):
    # Integer sum of reciprocal ranks times 60. Test the reported rounding bin.
    possibilities = []
    for n2 in range(495-first):
        for n3 in range(495-first-n2):
            for n4 in range(495-first-n2-n3):
                n5 = 494-first-n2-n3-n4
                score = 60*first + 30*n2 + 20*n3 + 15*n4 + 12*n5
                if abs(1000*score - mrr_thousandths*60*494)*2 < 60*494:
                    possibilities.append(9 + first + n2)
    return len(possibilities),min(possibilities),max(possibilities)


def source_screen(scores,proxy):
    out = []
    indices = range(5)
    for j in indices:
        choices = [i for i in indices if i!=j]
        own = max(choices,key=lambda i:scores[i][i])
        other = max(choices,key=lambda i:mean(scores[i][k] for k in choices if k!=i))
        proxy_pick = max(choices,key=lambda i:proxy[i][j])
        vals = [scores[i][j] for i in choices]
        out.append((mean(vals),scores[own][j],scores[other][j],scores[proxy_pick][j],max(vals)))
    print("Declines",sum(scores[i][j]<0 for i in indices for j in indices if i!=j),"/ 20")
    print("Target, uniform, own, other, proxy, hindsight (points)")
    for target, line in zip(NAMES,out):
        print(target,*(round(x/100,4) for x in line))
    print("Mean",*(round(mean(col)/100,4) for col in zip(*out)))


if __name__=="__main__":
    print("Direct ranker, compatible histograms and cap-two range", rank_two(439,942))
    print("Outcome only", rank_two(433,938))
    for label, scores, proxy in (("3B",THREE,SEVEN),("7B",SEVEN,THREE)):
        print(label)
        source_screen(scores,proxy)
