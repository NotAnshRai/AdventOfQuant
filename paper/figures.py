"""Small multiples and comparisons for the report. Rebuild with reproduce.py."""
from pathlib import Path
import csv
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
import numpy as np
import duel
ROOT=Path(__file__).resolve().parent
OUT=ROOT.parent/'figures'
ink,teal,rust,grey,grid = '#172f41','#006c66','#b44b2d','#586b7a','#d7e0e4'


def data(name):
    return np.genfromtxt(ROOT/'results'/(name+'.csv'),delimiter=',',names=True)


def style(ax):
    ax.grid(axis='y',color=grid,lw=.65)
    ax.set_axisbelow(True)
    ax.spines[['top','left','right']].set_visible(False)
    ax.spines['bottom'].set_color(grid)
    ax.tick_params(length=0,pad=5)


def finish(fig,name):
    fig.savefig(OUT/(name+'.png'),dpi=230,bbox_inches='tight',pad_inches=.065)
    plt.close(fig)


def auction_plots():
    real=data('auction_replay')
    syn=data('auction_synthetic')
    b=np.arange(101)
    fig,ax=plt.subplots(figsize=(9.5,3.15))
    style(ax)
    ax.plot(b,real['points'],color=teal,lw=2,label='Fixed 294 rivals')
    ax.plot(b,syn['mean_points'],color=grey,lw=1.7,ls='--',label='Weighted synthetic mean')
    ax.set(xticks=range(0,101,10),xlim=(-1,101),ylim=(24,114),yticks=(30,50,70,90),xlabel='Trial bid',ylabel='Tournament points')
    for a,tag,dx,dy in [(24,'24   /   98.94',2,10),(83,'83   /   42.57',-4,-14)]:
        y=real['points'][a]
        ax.scatter([a],[y],color=rust,zorder=4,s=38)
        ax.annotate(tag,(a,y),xytext=(dx,dy),textcoords='offset points',weight='bold',color=rust,
                    ha='left' if dx>0 else 'right',va='center',
                    bbox=dict(facecolor='white',edgecolor='none',pad=1.2,alpha=.94))
    ax.legend(loc='upper right',frameon=False,fontsize=10,ncol=1)
    finish(fig,'auction_replay')
    r=data('auction_pairs')
    fig,ax=plt.subplots(figsize=(9.4,2.65))
    style(ax)
    ax.step(b,r['matched_points'],where='mid',color=rust,lw=2,label='Rivals match')
    ax.step(b,r['split_points'],where='mid',color=teal,lw=2,label='Rivals differ')
    ax.axvline(40,color=grey,ls=':',lw=1.25)
    for key,col in [('split_points',teal),('matched_points',rust)]:
        y=r[key][40]
        ax.scatter([40],[y],s=37,color=col,zorder=3)
        ax.annotate(str(int(y)),(40,y),xytext=(5,-4 if y>85 else 6),textcoords='offset points',va='top' if y>85 else 'bottom',color=col,weight='bold')
    ax.set(xlabel='Trial bid',ylabel='Mean points',xlim=(-1,101),ylim=(24,106),xticks=range(0,101,10),yticks=(30,50,70,90))
    ax.legend(loc='upper left',ncol=1,frameon=False)
    finish(fig,'auction_pairs')
    fig,ax=plt.subplots(figsize=(9.4,2.65))
    style(ax)
    for i,color in [(5,teal),(82,rust),(4,grey)]:
        ax.plot([0,1],[syn['mean_points'][i],syn['equal_families'][i]],label='Bid '+str(i),lw=2,color=color)
    cross=data('auction_weights')['start'].max()
    ax.axvline(cross,color=ink,lw=1,ls=':')
    ax.text(cross+.015,63.04,'32% switch',color=ink,weight='bold',va='bottom')
    ax.set(xlim=(0,1),ylim=(62.84,66.14),ylabel='Mean points',xlabel='Weight shifted from the archived mix towards equal family weights')
    ax.xaxis.set_major_formatter(ticker.PercentFormatter(1,decimals=0))
    ax.legend(loc='upper right',frameon=False,ncol=3)
    finish(fig,'auction_weights')
    with open(ROOT/'results/auction_bands.csv') as f:
        bands=list(csv.DictReader(f))
    fig,ax=plt.subplots(figsize=(9.4,2.65))
    style(ax)
    pos=np.arange(len(bands))
    ax.axvspan(.5,2.5,color='#f9eee8',zorder=0)
    for dx,label,col,key in [(-.245,'Seven families',grey,'original_pct'),(0,'Second model','#94b7c4','other_pct'),(.245,'Actual rivals',teal,'rivals_pct')]:
        ax.bar(pos+dx,[float(z[key]) for z in bands],width=.227,color=col,label=label)
    ax.set(ylabel='Share of rivals',ylim=(0,25),yticks=[0,5,10,15,20],xticks=pos,
           xticklabels=[z['bids'].replace('-','–') for z in bands],xlim=(-.56,9.56))
    ax.yaxis.set_major_formatter(ticker.PercentFormatter(100,decimals=0))
    ax.legend(loc='upper right',ncol=3,frameon=False,fontsize=10,handlelength=1)
    finish(fig,'auction_bands')


def duel_plots():
    t=np.sort(np.r_[np.linspace(0,1,1001),75/98,145/177])
    f=np.array([[duel.expected_payoff(x,duel.mixture(z)) for z in t] for x in range(1,101)])
    fig,axes=plt.subplots(1,2,figsize=(9.6,3.02))
    for j,ax in enumerate(axes):
        style(ax)
        ax.axvspan(75/98,145/177,color='#e7f2ed')
        for i,col in [(39,teal),(49,'#336999'),(59,rust)]:
            ax.plot(t,f[i-1],lw=1.8,color=col,label=str(i))
        ax.plot(t,f.max(axis=0),ls=(0,(3.2,3.2)),lw=1.5,label='Best',color=ink)
        ax.set(xlabel='Weight on B',xlim=(0,1) if j==0 else (.70,.88),
               ylim=(-.22,.25) if j==0 else (.045,.112))
        ax.xaxis.set_major_formatter(ticker.PercentFormatter(1,decimals=0))
    axes[0].legend(ncol=2,frameon=False,loc='upper right',fontsize=9,handlelength=1.6)
    axes[0].set(ylabel='Expected payoff')
    axes[1].set_xticks([.70,.74,.78,.82,.86])
    axes[1].annotate('39 leads',(.793,.085),xytext=(.793,.101),ha='center',color=teal,
                     arrowprops=dict(arrowstyle='-',color=teal))
    fig.subplots_adjust(wspace=.23)
    finish(fig,'duel_sensitivity')
    r=data('duel_equilibrium')
    fig,ax=plt.subplots(figsize=(9.4,2.9))
    style(ax)
    ax.vlines(r['step'],0,100*r['lp'],color=teal,lw=1.65,label='Discrete solution')
    ax.plot(r['step'][33:],100*r['sampled'][33:],color=rust,lw=2,label='Sampled density')
    ax.yaxis.set_major_formatter(ticker.PercentFormatter(100,decimals=0))
    ax.set(xlim=(32.5,101),ylim=(0,7.5),ylabel='Probability',xlabel='Step')
    ax.legend(loc='upper right',ncol=2,frameon=False)
    finish(fig,'duel_equilibrium')
    r=data('duel_replay')
    fig,ax=plt.subplots(figsize=(9.4,2.6))
    style(ax)
    a=r['contribution_63_minus_67']
    ax.axhline(0,color=grey,lw=.75)
    ax.bar(r['step'],a*1000,width=.85,color=[rust if 64<=k<=66 else teal for k in r['step']])
    ax.annotate('64–66',xy=(65,a[64]*1000),xytext=(75,a[64]*900),weight='bold',color=rust,
                arrowprops=dict(arrowstyle='-',color=rust))
    ax.set(xlim=(.3,100.7),xticks=[1,10,20,30,40,50,60,70,80,90,100],xlabel='Rival step',ylabel='Payoff shift × 1,000')
    finish(fig,'duel_swing')


def draw():
    OUT.mkdir(exist_ok=True)
    plt.rcParams.update({'font.size':10.5,'axes.labelcolor':ink,'text.color':ink,
                         'xtick.color':grey,'ytick.color':grey,'axes.labelpad':6})
    auction_plots()
    duel_plots()


if __name__=='__main__':
    draw()
