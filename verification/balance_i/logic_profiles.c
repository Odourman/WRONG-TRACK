/* Independent restricted NMOS 6502 instruction harness for the exact F6 ROM.
 * Executes real cartridge instructions Reset, Frame bank-select prefix, Update,
 * MakeHud and AudioTick. No TIA raster, RIOT timing or cycle-accurate bus.
 * Thus calls to Update are LOGIC ticks, never Atari emulator/video frames.
 * RAM is mirrored at 0x80..ff and stack 0x180..1ff. Fail on unsupported opcode.
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <assert.h>
typedef uint8_t u8;typedef uint16_t u16;
static u8 rom[16384],ram[128],tia[64],A,X,Y,SP,P,bank,swcha,swchb,inpt4;
static u16 PC; static unsigned long long ins;
enum{C=1,Z=2,I=4,D=8,V=64,N=128};
static u8 rd(u16 a){a&=0x1fff;if(a>=0x1000){if(a>=0x1ff6&&a<=0x1ff9)bank=a-0x1ff6;return rom[bank*4096+(a&4095)];}if(a==0x280)return swcha;if(a==0x282)return swchb;if((a&0x280)==0x80)return ram[a&127];if((a&0x80)==0&& (a&0xf)==0xc)return inpt4;fprintf(stderr,"unexpected read %04x PC=%04x\n",a,PC);exit(3);}
static void wr(u16 a,u8 x){a&=0x1fff;if((a&0x280)==0x80){ram[a&127]=x;return;}if((a&0x80)==0){tia[a&63]=x;return;}fprintf(stderr,"unexpected write %04x\n",a);exit(3);}
static void nz(u8 x){P=(P&~(N|Z))|(x?0:Z)|(x&N);}static void carry(int c){P=(P&~C)|(c?C:0);}static u8 get(){return rd(PC++);}static u16 word(){u8 lo=get();return lo|((u16)get()<<8);}static void push(u8 v){wr(0x100|SP--,v);}static u8 pop(){return rd(0x100|++SP);}static void cmp(u8 a,u8 b){carry(a>=b);nz(a-b);}static void branch(int yes){int8_t d=(int8_t)get();if(yes)PC+=d;}
static void adc(u8 b){unsigned c=P&C;unsigned sum=A+b+c;u8 binary=sum;P=(P&~V)|((~(A^b)&(A^binary)&128)?V:0);if(P&D){unsigned lo=(A&15)+(b&15)+c;unsigned high=(A>>4)+(b>>4);if(lo>9){lo+=6;high++;}if(high>9)high+=6;carry(high>15);A=(high<<4)|(lo&15);nz(binary);}else{carry(sum>255);A=binary;nz(A);}}
static void sbc(u8 b){if(P&D){fprintf(stderr,"decimal SBC unsupported\n");exit(3);}adc(b^255);}
static void step(){u16 addr,old=PC;u8 op=get(),v;ins++;switch(op){
case 0xa9:A=get();nz(A);break;case 0xa5:A=rd(get());nz(A);break;case 0xb5:A=rd((u8)(get()+X));nz(A);break;case 0xad:A=rd(word());nz(A);break;case 0xbd:addr=word();A=rd(addr+X);nz(A);break;case 0xb9:addr=word();A=rd(addr+Y);nz(A);break;
case 0xa2:X=get();nz(X);break;case 0xa6:X=rd(get());nz(X);break;case 0xae:X=rd(word());nz(X);break;case 0xa0:Y=get();nz(Y);break;case 0xa4:Y=rd(get());nz(Y);break;case 0xb4:Y=rd((u8)(get()+X));nz(Y);break;case 0xbc:addr=word();Y=rd(addr+X);nz(Y);break;
case 0x85:wr(get(),A);break;case 0x95:addr=(u8)(get()+X);wr(addr,A);break;case 0x8d:wr(word(),A);break;case 0x9d:addr=word();wr(addr+X,A);break;case 0x99:addr=word();wr(addr+Y,A);break;case 0x91:addr=get();addr=rd(addr)|((u16)rd((u8)(addr+1))<<8);wr(addr+Y,A);break;case 0x86:wr(get(),X);break;case 0x84:wr(get(),Y);break;
case 0x29:A&=get();nz(A);break;case 0x25:A&=rd(get());nz(A);break;case 0x49:A^=get();nz(A);break;case 0x09:A|=get();nz(A);break;case 0x1d:addr=word();A|=rd(addr+X);nz(A);break;case 0x69:adc(get());break;case 0x65:adc(rd(get()));break;case 0xe9:sbc(get());break;case 0xe5:sbc(rd(get()));break;
case 0xc9:cmp(A,get());break;case 0xc5:cmp(A,rd(get()));break;case 0xe0:cmp(X,get());break;case 0xe4:cmp(X,rd(get()));break;case 0xc0:cmp(Y,get());break;
case 0xe6:addr=get();v=rd(addr)+1;wr(addr,v);nz(v);break;case 0xc6:addr=get();v=rd(addr)-1;wr(addr,v);nz(v);break;case 0xe8:X++;nz(X);break;case 0xca:X--;nz(X);break;case 0xc8:Y++;nz(Y);break;case 0x88:Y--;nz(Y);break;case 0xaa:X=A;nz(X);break;case 0x8a:A=X;nz(A);break;case 0xa8:Y=A;nz(Y);break;case 0x98:A=Y;nz(A);break;case 0x9a:SP=X;break;
case 0x0a:carry(A&128);A<<=1;nz(A);break;case 0x4a:carry(A&1);A>>=1;nz(A);break;case 0x18:P&=~C;break;case 0x38:P|=C;break;case 0xd8:P&=~D;break;case 0xf8:P|=D;break;case 0x78:P|=I;break;
case 0xf0:branch(P&Z);break;case 0xd0:branch(!(P&Z));break;case 0x90:branch(!(P&C));break;case 0xb0:branch(P&C);break;case 0x10:branch(!(P&N));break;case 0x30:branch(P&N);break;case 0x4c:PC=word();break;case 0x20:addr=word();v=(PC-1)>>8;push(v);push((u8)(PC-1));PC=addr;break;case 0x60:addr=pop();addr|=(u16)pop()<<8;PC=addr+1;break;case 0xea:break;default:fprintf(stderr,"unimplemented opcode %02x at %04x bank %d\n",op,old,bank);exit(3);}}
static void until(u16 end){for(int i=0;i<20000;i++){if(PC==end)return;step();}fprintf(stderr,"instruction limit PC %04x end %04x\n",PC,end);exit(3);}
static void call(u16 a){u8 before=SP;push(0xee);push(0xed);PC=a;until(0xeeee);assert(SP==before);}
#define M(a) ram[(a)&127]
static int bcd(u8 x){assert((x&15)<10&&(x>>4)<10);return (x>>4)*10+(x&15);}static int score(){return 100*bcd(M(0xb2))+bcd(M(0xde));}static int high(){return 100*bcd(M(0xb4))+bcd(M(0xb3));}
static unsigned long long hudchecks=0,scorechecks=0;
static const int font[10][5]={{7,5,5,5,7},{2,6,2,2,7},{6,1,7,4,7},{6,1,3,1,6},{5,5,7,1,1},{7,4,6,1,6},{3,4,7,5,7},{7,1,2,2,2},{7,5,7,5,7},{7,5,7,1,6}};
static int rev(int x){return ((x&4)>>2)|(x&2)|((x&1)<<2);}static int pair(int a,int b,int row,int reversed){int x=font[a][row],y=font[b][row];return reversed?rev(x)|(rev(y)<<4):(x<<5)|(y<<1);}
static void hudcheck(){int sc=score(),hi=high(),pip[]={0,16,48,112};for(int row=0;row<5;row++){int exp[]={pip[M(0xdf)],pair(sc/1000,sc/100%10,row,0),pair(sc/10%10,sc%10,row,1),pip[M(0xdd)],pair(hi/1000,hi/100%10,row,0),pair(hi/10%10,hi%10,row,1)};for(int col=0;col<6;col++){assert(M(0x90+5*col+row)==exp[col]);hudchecks++;}assert(M(0xbe + row)==(M(0xae)==1?font[M(0xb0)][row]<<5:0));hudchecks++;}}
static void reset(){memset(ram,0,sizeof ram);memset(tia,0,sizeof tia);bank=3;PC=rd(0xfffc)|((u16)rd(0xfffd)<<8);swcha=swchb=inpt4=255;until(0xf024);assert(M(0xf9)==0xa5&&SP==255);}
static void tick(int code){swcha=255;swchb=255;inpt4=255;if(code&1)swcha&=~0x20;else swcha&=~0x10;if(code&2)inpt4=0;if(code&4)swchb&=~1;if(code&8)swcha|=0x30;if(code&16)swcha&=~0x30;PC=0xf024;until(0xf048);assert(bank==M(0xaf));call(0xf36a);call(0xf6e5);hudcheck();call(0xf78f);assert(M(0xf9)==0xa5&&SP==255);}

static unsigned rng;
static int signal_clock(){if(rom[0xd61]!=0xa5)return M(0xe3)&127;u8 a=A,x=X,y=Y,p=P;u16 pc=PC;call(0xfd61);int result=A;A=a;X=x;Y=y;P=p;PC=pc;return result;}
static unsigned randu(){rng^=rng<<13;rng^=rng>>17;rng^=rng<<5;return rng;}

/* New independent decision policies. CPU core and HUD oracle reused from lab;
 * these are restricted 6502 Update calls, not full emulator frames. */
int main(int argc,char**argv){
 assert(argc==5);FILE*f=fopen(argv[1],"rb");assert(f&&fread(rom,1,16384,f)==16384&&fgetc(f)==EOF);fclose(f);reset();
 int profile=atoi(argv[2]), n=atoi(argv[3]);rng=atoi(argv[4]);unsigned seed=rng;
 int active=0,crashes=0,go=0,deliver=0,risk=0,attempt=0,first9=-1,firstgo=-1,firstloss=-1,cap=-1,maxlevel=1,delayed=0,missed=0,gatecrash=0,outercrash=0,unknowncrash=0,firstlevel=1,firstscore=0,firstsession=0;
 int prevdest=-1,prevphase=-1,prevlevel=-1,choice=0,delay=0,keep=0;
 int levels[10]={0},losses[10]={0},risks[10]={0},safe[10]={0},tries[10]={0};
 for(int i=0;i<n;i++){
  int screen=M(0xae),level=M(0xb0),cargo=M(0xdd),phase=M(0xdc),dest=M(0xdb),clock=M(0xe3)&127,gate=M(0xb5),warn=M(0xb6),bank=(level-1)&1,code=0,prevflash=M(0xe2),prevscore=score();
  int first=bank?0x25:0x24,outer=bank?0x2b:0x2a,rs=bank?0x57:0x58;
  if(screen!=1){code=M(0xe1)?0:2;prevdest=-1;}
  else {
   active++;levels[level]++;
   if(dest!=prevdest||phase<prevphase||level!=prevlevel){choice=0;delay=0;keep=0;
    if(dest==first||dest==outer||dest==rs){unsigned r=randu()%100;
     if(dest==first||dest==outer){choice=1;
       if(profile==0){choice=r<65;delay=randu()%13;}
       if(profile==1){choice=r<88;delay=randu()%10;}
       if(profile==5||profile==6||profile==7||profile==9||profile==10){choice=r<95;delay=randu()%6;}
       if(profile==8){choice=r<55;delay=randu()%12;}
       if(profile==12){choice=r<90;delay=randu()%9;}
       if(profile==13){choice=r<75;delay=randu()%9;}
     }else{
       int sig=signal_clock(),blue=sig<warn,yellow=sig<gate;
       int t=(clock+(0x5e - dest)*8-phase)&127;
       int ok=1;for(int k=0;k<8;k++){if(((t+k)&127)>=gate||((t+16+k)&127)>=gate)ok=0;}
       switch(profile){
        case 0: choice=r<45;delay=randu()%13;break;
        case 1: choice=r<60;delay=randu()%10;break;
        case 2: choice=0;break;
        case 3: choice=1;break;
        case 4: choice=blue;break;
        case 5: choice=blue;delay=randu()%7;break;
        case 6: choice=yellow;delay=randu()%7;break;
        case 7: choice=blue?(r>=10):(r<10);delay=randu()%9;break;
        case 8: choice=r<50;delay=randu()%12;break;
        case 9: choice=yellow&&(M(0xdf)>1||r<30);delay=randu()%5;break;
        case 10: choice=blue&&cargo>0&&r<80;delay=randu()%8;break;
        case 11: choice=ok;break;
        case 12: choice=blue;delay=6+randu()%5;break;
        case 13: choice=(sig>=gate);delay=randu()%9;break;
        case 14: choice=(level<=2)||blue;break;
        case 15: choice=yellow;break;
       }
       if(choice){if(delay>=8)missed++;else{attempt++;tries[level]++;}}
     }
     if(choice&&delay>0)delayed++;
    }
   }
   code=(choice&&phase>=delay)?1:0;
  }
  prevdest=screen==1?dest:-1;prevphase=phase;prevlevel=level;
  tick(code);int sc=score(),lv=M(0xb0),state=M(0xae);assert(sc>=0&&sc<=9999&&high()>=sc&&lv>=1&&lv<=9&&M(0xdd)<=3&&M(0xdf)<=3&&M(0xdc)<=7&&state<=2);
  if(screen==1&&phase==7&&cargo>0&&(dest==0x5d||dest==0x8e)){
    int add=10*cargo*cargo+(dest==0x8e?10*cargo:0);int want=prevscore+add;if(want>9999)want=9999;assert(sc==want);
    deliver++;if(dest==0x8e){risk++;risks[level]++;}else safe[level]++;
  }
  if(M(0xe2)==24&&prevflash!=24){crashes++;losses[level]++;if(firstloss<0)firstloss=i;int k=(M(0xe4)-1)*2;if(k>=0&&k<7){if(M(0xd4+k)==0x8a)gatecrash++;else if(M(0xd4+k)==0x2c)outercrash++;else unknowncrash++;}else unknowncrash++;}
  if(!go){firstlevel=lv;firstscore=sc;firstsession++;}if(screen==1&&state==2){go++;if(firstgo<0)firstgo=i;}
  if(lv>maxlevel)maxlevel=lv;if(lv==9&&first9<0)first9=i;if(sc==9999&&cap<0)cap=i;
 }
 printf("%d,%u,%d,%d,%d,%d,%d,%d,%d,%d,%d,%d,%d,%d,%d,%d,%d,%d,%d,%d,%d,%llu",profile,seed,n,active,high(),maxlevel,first9,firstgo,firstloss,cap,deliver,risk,attempt,crashes,go,gatecrash,outercrash,unknowncrash,missed,firstlevel,firstscore,hudchecks);
 for(int l=1;l<=9;l++)printf(",%d:%d:%d:%d:%d",levels[l],losses[l],safe[l],risks[l],tries[l]);puts("");
 return 0;
}
