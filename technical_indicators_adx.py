def PositiveDM(today_high,yesterday_high,yesterday_low,today_low):
    if ((today_high - yesterday_high)> (yesterday_low - today_low)):
        positiveDM=max(today_high-yesterday_high,0)
    else:
        positiveDM=0
    return round(positiveDM,2)
def NegativeDM(today_high,yesterday_high,yesterday_low,today_low):
    if(yesterday_low-today_low>today_high-yesterday_high):
        negativeDM=max(yesterday_low-today_low,0)
    else:
        negativeDM=0
    return round(negativeDM,2)

def DI_DIFF(positiveDI,negativeDI):
    return round(abs(positiveDI-negativeDI),2)
def DI_SUM(positiveDI,negativeDI):
    return round(positiveDI+negativeDI,2)

def DI14(DM,TR):
    return round((100*(DM/TR)),2)

def DX(DI_diff,DI_sum):
    return round(100*(DI_diff/DI_sum),2)

def ADX(DX,length=14):
    if len(DX)!=length:
        return False
    sum=0
    for i in range(len(DX)):
        sum=round(sum+DX[i],2)
    adx=round(sum/length,2)
    return adx

def ADX_helper(highs,lows,closes,length=14):
    longer14_flag= None
    TRs=[]
    positiveDMs=[]
    negativeDMs=[]
    if (len(closes)==len(lows)) and (len(closes)==len(highs)):
        for i in range(1,len(highs)):
            if i<=14:
                TRs+=[TR(highs[i],lows[i],closes[i-1])]
                positiveDMs+=[PositiveDM(highs[i],highs[i-1],lows[i-1],lows[i])]
                negativeDMs+=[NegativeDM(highs[i],highs[i-1],lows[i-1],lows[i])]
            else:
                longer14_flag=True
                TRs=TRs[1:]
                positiveDMs=positiveDMs[1:]
                negativeDMs=negativeDMs[1:]
                TRs+=[TR(highs[i],lows[i],closes[i-1])]
                # print('SSSSSSSSSSSSSSSS',TRs)
                positiveDMs+=[PositiveDM(highs[i],highs[i-1],lows[i-1],lows[i])]
                negativeDMs+=[NegativeDM(highs[i],highs[i-1],lows[i-1],lows[i])]
    print('sssssssssssssss',TRs,'\t',positiveDMs,'\t',negativeDMs)
    Tr14=round(sum(TRs),2)
    PositiveDM14=round(sum(positiveDMs),2)
    NegativeDM14=round(sum(negativeDMs),2)
    print('Tr14: ',Tr14)
    print(PositiveDM14)
    print(NegativeDM14)
    Positive_DI=DI14(PositiveDM14,Tr14)
    Negative_DI=DI14(NegativeDM14,Tr14)
    print(Positive_DI)
    print(Negative_DI)
    DI_diff=DI_DIFF(Positive_DI,Negative_DI)
    DI_sum=DI_SUM(Positive_DI,Negative_DI)
    print(DI_diff)
    print(DI_sum)
    dx=DX(DI_diff,DI_sum)
    print(dx)
    return dx


def chunker(prices,n):
    DX_LIST=[]
    chunks=list(Chunks(prices,n))
    print(chunks)

def chunker_user(highs,lows,closes,length=15):
    dxs=[]
    highs=list(Chunks(highs,length))
    lows=list(Chunks(lows,length))
    closes=list(Chunks(closes,length))
    for i in range(len(highs)):
        dxs+=[ADX_helper(highs[i],lows[i],closes[i])]
    print('\n\n')
    print(dxs)