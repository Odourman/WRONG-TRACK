#define _GNU_SOURCE
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef struct {int freq;uint16_t format;uint8_t channels,silence;uint16_t samples,padding;uint32_t size;void(*cb)(void*,uint8_t*,int);void* user;} Spec;
static Spec original; static FILE *audio,*video; static int frame;
static void capture(void*u,uint8_t*b,int n){original.cb(u,b,n);if(audio)fwrite(b,1,n,audio);}
unsigned SDL_OpenAudioDevice(const char*n,int rec,Spec*d,Spec*o,int a){unsigned(*fn)(const char*,int,Spec*,Spec*,int)=dlsym(RTLD_NEXT,"SDL_OpenAudioDevice");original=*d;Spec s=*d;audio=fopen("pcm.raw","wb");s.cb=capture;unsigned id=fn(n,rec,&s,o,a);Spec *q=o?o:&s;fprintf(stderr,"audio %d %x %d %u\n",q->freq,q->format,q->channels,id);return id;}
static void key(int sc,int sym,int down){int(*push)(void*)=dlsym(RTLD_NEXT,"SDL_PushEvent");int e[16]={down?768:769,0,1,down,sc,sym};push(e);fprintf(stderr,"input %d %d %d\n",frame,sc,down);}
int SDL_UpdateTexture(void*t,const int*r,const void*p,int pitch){int(*fn)(void*,const int*,const void*,int)=dlsym(RTLD_NEXT,"SDL_UpdateTexture");int(*query)(void*,unsigned*,int*,int*,int*)=dlsym(RTLD_NEXT,"SDL_QueryTexture");int w,h;unsigned fmt;query(t,&fmt,NULL,&w,&h);if(r){w=r[2];h=r[3];}if(frame<3)fprintf(stderr,"video %d %d %x %d\n",w,h,fmt,pitch);
 if(w==160||w==320){if(!video)video=fopen("frames.raw","wb");for(int y=0;y<h;y++)fwrite((char*)p+y*pitch,4,w,video);frame++;
 if(frame==120)key(44,32,1);if(frame==135)key(44,32,0);
 const int dirs[]={79,81,80,82};int period=180; if(frame>=140 && (frame-140)%period==0){int i=((frame-140)/period)%4; if(frame>140)key(dirs[(i+3)%4],(1<<30)|dirs[(i+3)%4],0);key(dirs[i],(1<<30)|dirs[i],1);}
 if(frame>=1800 && frame%1800==0)key(58,(1<<30)|58,1); if(frame>=1810 && frame%1800==10)key(58,(1<<30)|58,0); // SELECT warm restart for varied epochs
 if(frame%600==0){fflush(video);fprintf(stderr,"FRAME %d\n",frame);}
 if(frame>=atoi(getenv("N"))){fflush(NULL);_Exit(0);}}
 return fn(t,r,p,pitch);}
