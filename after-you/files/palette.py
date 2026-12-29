"""Independent percussion and single gestures. All timing is in the Songz lanes."""
from piece import *
from scipy.io import wavfile
from scipy.signal import butter,sosfilt
import numpy as np
rng=np.random.default_rng(bpm)
sr=48000
t=np.arange(sr)/sr
def noise(lo,hi):
 x=sosfilt(butter(3,[lo,hi],fs=sr,btype='bandpass',output='sos'),rng.normal(size=sr))
 return x/np.std(x)
def osc(f):return np.sin(np.cumsum(f+t*0)*2*np.pi/sr)
def hit(name,x,seconds):
 y=x[:round(sr*seconds)].copy()
 y[:40]*=np.linspace(0,1,40);y[-600:]*=np.linspace(1,0,600)**2
 wavfile.write(D/'Assets'/name,sr,np.int16(31900*y/np.max(abs(y))))
x=noise(4700,12100)*(.32+.68*np.sin(2*np.pi*(110 if second else 76)*t)**2)
hit('11 Seed.wav',np.tanh(x*.85)*(1-np.exp(-t/.004))*np.exp(-t/.021),.094)
dur=60/bpm*.985
f=440.0
hit('12 Suck.wav',(.66*noise(1700,6500)+osc(f*(1-.3*(t-dur)**2))*.54+osc(f*2)*.15)*np.exp(11*(t-dur)),dur)
# A breathy bent whistle, D5. No vocal or bird recordings.
f=587.33*(1-.37*np.exp(-t/.018)+.028*np.sin(53*t)-.08*(t/.22)**2)
x=.74*osc(f)+.21*osc(2.003*f)+.12*osc(3.001*f)+.044*noise(1800,7100)
hit('13 Whistle.wav',x*(1-np.exp(-t/.011))*np.exp(-t/.076),.213)
# Short hollow porcelain bell, D5
f=587.33
x=osc(f)+.42*osc(1.006*f)+.71*osc(2.73*f)*np.exp(-t/.036)+.35*osc(4.12*f)*np.exp(-t/.018)
hit('14 Porcelain.wav',x*(1-np.exp(-t/.0017))*np.exp(-t/.087),.225)
