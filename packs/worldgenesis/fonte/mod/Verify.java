import wg.bridge.Atlas;
import java.nio.file.*;
import java.nio.*;
import java.io.*;
class Verify {
 public static void main(String[] args)throws Exception {
  for(String file:args){
   Path p=Path.of(file);
   Atlas a=Atlas.read(p);
   byte[] bytes;
   try(var raw=Files.newInputStream(p);var in=file.endsWith(".gz")?new java.util.zip.GZIPInputStream(raw):raw){bytes=in.readAllBytes();}
   ByteBuffer b=ByteBuffer.wrap(bytes).position(24);
   int step=Atlas.WIDTH/a.w;
   for(int j=0;j<a.h;j++)for(int i=0;i<a.w;i++){
    int x=(i-a.originX)*step,z=(j-a.originY)*step;
    for(int k=0;k<6;k++){
     float v=b.getShort()/(k==0||k==2?1f:100f);
     if(a.sample(k,x,z)!=v || a.sample(k,x+Atlas.WIDTH,z)!=v)throw new AssertionError();
     float mid=(v+a.sample(k,x+step,z))/2;
     if(Math.abs(mid-a.sample(k,x+step/2,z))>.001f)throw new AssertionError();
    }
    if(a.warmth(x,z)<0||a.warmth(x,z)>1||a.humidity(x,z)<0||a.humidity(x,z)>1||(a.continental(x,z)>.327f)!=(a.sample(0,x,z)>0))throw new AssertionError();
   }
   for(int x=-18432;x<=18432;x+=step){
    for(int z:new int[]{-a.originY*step-384,(a.h-1-a.originY)*step+384}){
     if(a.continental(x,z)>.05f||a.warmth(x,z)!=0)throw new AssertionError("polar cap");
    }
   }
   Path bad=Files.createTempFile("corrupt",".wga");
   try{
    bytes[31]^=1;
    Files.write(bad,bytes);
    try {Atlas.read(bad);throw new AssertionError();}catch(IOException expected){if(!expected.getMessage().contains("CRC"))throw expected;}
   }finally{Files.deleteIfExists(bad);}
   System.out.println("PASS seed="+a.seed+" width="+a.w+" values="+6*a.w*a.h+" wrap interpolation range coast CRC");
  }
 }
}
