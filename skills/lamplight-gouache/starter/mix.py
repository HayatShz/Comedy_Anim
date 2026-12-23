"""python3 mix.py  ->  mix.wav and film.srt. Edit the cues to match your shots."""
import sys,os; h=os.path.dirname(os.path.abspath(__file__)); SK=os.environ.get('LG_SKILL',os.path.join(h,'..')); sys.path[:0]=[SK+'/scripts',SK+'/library',h]
from film import film
from sound import Mix
m=Mix(film,h+'/vo'); m.voices(pan=dict(N=-.10,K=.10),room='hut'); m.rain(0,film.total)
sea=next(k for k in film.takes if k['shot']=='sea'); m.paper(sea['a']-.1,-26,.5)
m.finish(h+'/mix.wav'); m.srt(h+'/film.srt')
