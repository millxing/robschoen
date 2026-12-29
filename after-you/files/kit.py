"""Six independent one-shots. No musical phrases or audio from the reference."""
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfilt
from pathlib import Path
D=Path(__file__).resolve().parents[1]
s=48000;t=np.arange(s)/s
rng=np.random.default_rng(90655)
def noise(a,b):
 x=sosfilt(butter(3,[a,b],fs=s,btype='bandpass',output='sos'),rng.normal(size=s))
 return x/np.std(x)
def tone(f):return np.sin(2*np.pi*np.cumsum(f)/s)
def save(n,y,ms):
 y=y[:ms*48].copy();y[:14]*=np.linspace(0,1,14);y[-550:]*=np.linspace(1,0,550)**2
 wavfile.write(D/'Assets'/(n+'.wav'),s,(y/max(abs(y))*32100).astype('int16'))
kick=tone(52+119*np.exp(-t/.016)+590*np.exp(-t/.0022)+9*np.exp(-t/.06))
save('01 Rubber',np.tanh(1.82*kick*np.exp(-t/.133)+.23*noise(1100,4600)*np.exp(-t/.005)),342)
save('02 Palm',np.tanh(.94*tone(173+136*np.exp(-t/.012))*np.exp(-t/.041)+.63*noise(900,8500)*np.exp(-t/.035)),142)
bursts=sum(np.where(t>=i,np.exp(-(t-i)/.0055),0)for i in [0,.009,.0185,.029])
save('03 Crowd',np.tanh(noise(930,2930)*(.7*bursts+.27*np.exp(-t/.075))+.23*noise(2700,9000)*np.exp(-t/.046)),240)
metal=sum(np.sign(np.sin(t*2*np.pi*f))for f in [351,497,630,827,1031,1409])
z=sosfilt(butter(4,[6600,13500],fs=s,btype='bandpass',output='sos'),metal)+noise(5200,14400)*.67
save('04 Tip',z*np.exp(-t/.013),65)
save('05 Lift',(.7*z+.3*noise(7200,10500))*(np.exp(-t/.067)+.4*np.exp(-t/.009)),218)
save('06 Cork',.81*tone(312+104*np.exp(-t/.006))*np.exp(-t/.046)+.44*tone(627+365*np.exp(-t/.008))*np.exp(-t/.017)+.16*noise(590,2300)*np.exp(-t/.004),155)
