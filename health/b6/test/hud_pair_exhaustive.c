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
static u16 PC; static unsigned long long ins,cy; static int minsp=255;
enum{C=1,Z=2,I=4,D=8,V=64,N=128};
static u8 rd(u16 a){a&=0x1fff;if(a>=0x1000){if(a>=0x1ff6&&a<=0x1ff9)bank=a-0x1ff6;return rom[bank*4096+(a&4095)];}if(a==0x280)return swcha;if(a==0x282)return swchb;if((a&0x280)==0x80)return ram[a&127];if((a&0x80)==0&& (a&0xf)==0xc)return inpt4;fprintf(stderr,"unexpected read %04x PC=%04x\n",a,PC);exit(3);}
static void wr(u16 a,u8 x){a&=0x1fff;if((a&0x280)==0x80){ram[a&127]=x;return;}if((a&0x80)==0){tia[a&63]=x;return;}fprintf(stderr,"unexpected write %04x\n",a);exit(3);}
static void nz(u8 x){P=(P&~(N|Z))|(x?0:Z)|(x&N);}static void carry(int c){P=(P&~C)|(c?C:0);}static u8 get(){return rd(PC++);}static u16 word(){u8 lo=get();return lo|((u16)get()<<8);}static void push(u8 v){wr(0x100|SP--,v);if(SP<minsp)minsp=SP;}static u8 pop(){return rd(0x100|++SP);}static void cmp(u8 a,u8 b){carry(a>=b);nz(a-b);}static void branch(int yes){int8_t d=(int8_t)get();if(yes){u16 old=PC;PC+=d;cy+=1+((old>>8)!=(PC>>8));}}
static void adc(u8 b){unsigned c=P&C;unsigned sum=A+b+c;u8 binary=sum;P=(P&~V)|((~(A^b)&(A^binary)&128)?V:0);if(P&D){unsigned lo=(A&15)+(b&15)+c;unsigned high=(A>>4)+(b>>4);if(lo>9){lo+=6;high++;}if(high>9)high+=6;carry(high>15);A=(high<<4)|(lo&15);nz(binary);}else{carry(sum>255);A=binary;nz(A);}}
static void sbc(u8 b){if(P&D){fprintf(stderr,"decimal SBC unsupported\n");exit(3);}adc(b^255);}
static const unsigned char cyclebase[256]={[0xa9]=2,[0xa2]=2,[0xa0]=2,[0x29]=2,[0x49]=2,[0x09]=2,[0x69]=2,[0xe9]=2,[0xc9]=2,[0xe0]=2,[0xc0]=2,[0xe8]=2,[0xca]=2,[0xc8]=2,[0x88]=2,[0xaa]=2,[0x8a]=2,[0xa8]=2,[0x98]=2,[0x9a]=2,[0x0a]=2,[0x4a]=2,[0x18]=2,[0x38]=2,[0xd8]=2,[0xf8]=2,[0x78]=2,[0xf0]=2,[0xd0]=2,[0x90]=2,[0xb0]=2,[0x10]=2,[0x30]=2,[0xea]=2,[0xa5]=3,[0xa6]=3,[0xa4]=3,[0x85]=3,[0x86]=3,[0x84]=3,[0x25]=3,[0x65]=3,[0xe5]=3,[0xc5]=3,[0xe4]=3,[0x4c]=3,[0xb5]=4,[0xad]=4,[0xbd]=4,[0xb9]=4,[0xae]=4,[0xb4]=4,[0xbc]=4,[0x95]=4,[0x8d]=4,[0x1d]=4,[0x79]=4,[0x7d]=4,[0x9d]=5,[0x99]=5,[0xe6]=5,[0xc6]=5,[0xb1]=5,[0x15]=4,[0xdd]=4,[0x11]=5,[0x91]=6,[0x20]=6,[0x60]=6};
static void step(){u16 addr,old=PC;u8 op=get(),v;ins++;if(!cyclebase[op]){fprintf(stderr,"unsupported opcode %02x PC %04x\n",op,old);exit(3);}cy+=cyclebase[op];switch(op){
case 0xa9:A=get();nz(A);break;case 0xa5:A=rd(get());nz(A);break;case 0xb5:A=rd((u8)(get()+X));nz(A);break;case 0xad:A=rd(word());nz(A);break;case 0xbd:addr=word();cy+=((addr&255)+X>255);A=rd(addr+X);nz(A);break;case 0xb9:addr=word();cy+=((addr&255)+Y>255);A=rd(addr+Y);nz(A);break;
case 0xb1:addr=get();addr=rd(addr)|((u16)rd((u8)(addr+1))<<8);cy+=((addr&255)+Y>255);A=rd(addr+Y);nz(A);break;case 0xa2:X=get();nz(X);break;case 0xa6:X=rd(get());nz(X);break;case 0xae:X=rd(word());nz(X);break;case 0xa0:Y=get();nz(Y);break;case 0xa4:Y=rd(get());nz(Y);break;case 0xb4:Y=rd((u8)(get()+X));nz(Y);break;case 0xbc:addr=word();cy+=((addr&255)+X>255);Y=rd(addr+X);nz(Y);break;
case 0x85:wr(get(),A);break;case 0x95:addr=(u8)(get()+X);wr(addr,A);break;case 0x8d:wr(word(),A);break;case 0x9d:addr=word();wr(addr+X,A);break;case 0x99:addr=word();wr(addr+Y,A);break;case 0x91:addr=get();addr=rd(addr)|((u16)rd((u8)(addr+1))<<8);wr(addr+Y,A);break;case 0x86:wr(get(),X);break;case 0x84:wr(get(),Y);break;
case 0x29:A&=get();nz(A);break;case 0x25:A&=rd(get());nz(A);break;case 0x49:A^=get();nz(A);break;case 0x15:A|=rd((u8)(get()+X));nz(A);break;case 0x09:A|=get();nz(A);break;case 0x11:addr=get();addr=rd(addr)|((u16)rd((u8)(addr+1))<<8);cy+=((addr&255)+Y>255);A|=rd(addr+Y);nz(A);break;case 0x1d:addr=word();cy+=((addr&255)+X>255);A|=rd(addr+X);nz(A);break;case 0x79:addr=word();cy+=((addr&255)+Y>255);adc(rd(addr+Y));break;case 0x7d:addr=word();cy+=((addr&255)+X>255);adc(rd(addr+X));break;case 0x69:adc(get());break;case 0x65:adc(rd(get()));break;case 0xe9:sbc(get());break;case 0xe5:sbc(rd(get()));break;
case 0xdd:addr=word();cy+=((addr&255)+X>255);cmp(A,rd(addr+X));break;case 0xc9:cmp(A,get());break;case 0xc5:cmp(A,rd(get()));break;case 0xe0:cmp(X,get());break;case 0xe4:cmp(X,rd(get()));break;case 0xc0:cmp(Y,get());break;
case 0xe6:addr=get();v=rd(addr)+1;wr(addr,v);nz(v);break;case 0xc6:addr=get();v=rd(addr)-1;wr(addr,v);nz(v);break;case 0xe8:X++;nz(X);break;case 0xca:X--;nz(X);break;case 0xc8:Y++;nz(Y);break;case 0x88:Y--;nz(Y);break;case 0xaa:X=A;nz(X);break;case 0x8a:A=X;nz(A);break;case 0xa8:Y=A;nz(Y);break;case 0x98:A=Y;nz(A);break;case 0x9a:SP=X;break;
case 0x0a:carry(A&128);A<<=1;nz(A);break;case 0x4a:carry(A&1);A>>=1;nz(A);break;case 0x18:P&=~C;break;case 0x38:P|=C;break;case 0xd8:P&=~D;break;case 0xf8:P|=D;break;case 0x78:P|=I;break;
case 0xf0:branch(P&Z);break;case 0xd0:branch(!(P&Z));break;case 0x90:branch(!(P&C));break;case 0xb0:branch(P&C);break;case 0x10:branch(!(P&N));break;case 0x30:branch(P&N);break;case 0x4c:PC=word();break;case 0x20:addr=word();v=(PC-1)>>8;push(v);push((u8)(PC-1));PC=addr;break;case 0x60:addr=pop();addr|=(u16)pop()<<8;PC=addr+1;break;case 0xea:break;default:fprintf(stderr,"unimplemented opcode %02x at %04x bank %d\n",op,old,bank);exit(3);}}
static void until(u16 end){for(int i=0;i<20000;i++){if(PC==end)return;step();}fprintf(stderr,"instruction limit PC %04x end %04x\n",PC,end);exit(3);}
static void call(u16 a){u8 before=SP;push(0xee);push(0xed);PC=a;until(0xeeee);assert(SP==before);}
#define M(a) ram[(a)&127]
static int bcd(u8 x){assert((x&15)<10&&(x>>4)<10);return (x>>4)*10+(x&15);}static int score(){return 100*bcd(M(0xb2))+bcd(M(0xde));}static int high(){return 100*bcd(M(0xb4))+bcd(M(0xb3));}



int main(int argc,char **argv){assert(argc==2);FILE*f=fopen(argv[1],"rb");assert(f&&fread(rom,1,16384,f)==16384);fclose(f);int checks=0;unsigned long long min=999999,max=0;const int ptrs[]={0x95,0x9a,0xa4,0xa9};for(int b=0;b<2;b++)for(int rev=0;rev<2;rev++)for(int hi=0;hi<10;hi++)for(int lo=0;lo<10;lo++)for(int dst=0;dst<4;dst++){bank=b;memset(ram,0xa5,sizeof(ram));M(0x8e)=ptrs[dst];M(0x8f)=0;M(0xbc)=rev;A=(hi<<4)|lo;X=Y=P=0;SP=255;minsp=255;cy=0;call(0xf750);assert(SP==255&&minsp==253);for(int row=0;row<5;row++){int h=(rev?0xcfd:0xc99)+5*hi+row;int l=(rev?0xd2f:0xccb)+5*lo+row;assert(M(ptrs[dst]+row)==(rom[b*4096+h]|rom[b*4096+l]));checks++;}for(int a=0x80;a<=0xf9;a++)if(!(a>=ptrs[dst]&&a<ptrs[dst]+5)&&a!=0x8e&&a!=0x8f&&a!=0xbc&&a!=0xb9&&a!=0xba&&a!=0xbb)assert(M(a)==0xa5);if(cy<min)min=cy;if(cy>max)max=cy;}printf("{\"calls\":1600,\"glyph_byte_checks\":%d,\"min_cycles\":%llu,\"max_cycles\":%llu,\"min_sp\":253}\n",checks,min,max);return 0;}
