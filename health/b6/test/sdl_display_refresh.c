#define _GNU_SOURCE
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
typedef struct { uint32_t format; int w,h,refresh_rate; void *driverdata; } SDL_DisplayMode;
int SDL_GetCurrentDisplayMode(int i, SDL_DisplayMode *m) {
 int (*orig)(int,SDL_DisplayMode*)=dlsym(RTLD_NEXT,"SDL_GetCurrentDisplayMode");
 int rc=orig(i,m); if(rc==0 && m->refresh_rate==0) { fprintf(stderr,"HOST DISPLAY ONLY: SDL refresh 0 -> 60 Hz\n"); m->refresh_rate=60; } return rc;
}
int SDL_GetDisplayDPI(int i,float*d,float*h,float*v){
 int (*orig)(int,float*,float*,float*)=dlsym(RTLD_NEXT,"SDL_GetDisplayDPI");
 int rc=orig(i,d,h,v); if(rc!=0){fprintf(stderr,"HOST DISPLAY ONLY: unavailable SDL DPI -> 96\n");if(d)*d=96;if(h)*h=96;if(v)*v=96;return 0;}return rc;
}
