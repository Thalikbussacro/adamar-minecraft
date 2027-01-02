package wg.bridge;
import java.io.*;
import java.nio.file.*;
import java.util.zip.CRC32;
import java.util.zip.CheckedInputStream;

/** Immutable atlas. x wraps, z clamps. Width is 36,864 blocks. */
public final class Atlas {
 public static final int WIDTH=36864;
 public final int w,h,originX,originY;
 public final long seed;
 private final float[][] planes;
 public static final int HEIGHT=0,TEMP=1,RAIN=2,CURRENT_EAST=3,CURRENT_SOUTH=4,ANOMALY=5;
 private Atlas(DataInputStream in,CRC32 crc)throws IOException{
  if(in.readInt()!=0x57474133)throw new IOException("WGA3 expected");
  w=in.readInt();h=in.readInt();seed=Integer.toUnsignedLong(in.readInt());originX=in.readInt();originY=in.readInt();
  if((w!=384&&w!=768&&w!=1536)||h!=w/2||originX<0||originX>=w||originY<0||originY>=h)throw new IOException("Invalid atlas grid");
  planes=new float[6][w*h];
  for(int i=0;i<w*h;i++)for(int k=0;k<6;k++)planes[k][i]=in.readShort()/(k==0||k==2?1f:100f);
  long expected=crc.getValue();
  if(Integer.toUnsignedLong(in.readInt())!=expected||in.read()!=-1)throw new IOException("Atlas length/CRC mismatch");
  if(planes[0][originY*w+originX]<=0)throw new IOException("Origin must be dry");
 }
 public static Atlas read(Path p)throws IOException{
  CRC32 crc=new CRC32();
  try(var raw=new BufferedInputStream(Files.newInputStream(p));
      var data=p.toString().endsWith(".gz")?new java.util.zip.GZIPInputStream(raw):raw;
      var in=new DataInputStream(new CheckedInputStream(new BufferedInputStream(data),crc))){
   return new Atlas(in,crc);
  }
 }
 public float sample(int k,float x,float z){
  double u=x*(double)w/WIDTH+originX,v=Math.clamp(z*(double)w/WIDTH+originY,0,h-1);
  int i=Math.floorMod((int)Math.floor(u),w),j=(int)v,r=(i+1)%w,b=j*w,d=Math.min(h-1,j+1)*w;
  float dx=(float)(u-Math.floor(u)),dz=(float)(v-j);
  float[] a=planes[k];
  float top=a[b+i]+dx*(a[b+r]-a[b+i]),bottom=a[d+i]+dx*(a[d+r]-a[d+i]);
  return top+dz*(bottom-top);
 }
 // Outside the measured atlas, taper into polar sea over 384 blocks.
 public float polarBlend(float z){
  float row=z+originY*(WIDTH/w);
  float t=Math.clamp(Math.max(-row,row-(h-1)*(WIDTH/w))/384f,0f,1f);
  return t*t*(3-2*t);
 }
 public float continental(float x,float z){
  float e=sample(HEIGHT,x,z);
  float coast=e<=0? .327f/(1-e/300f): .327f+ .66f*e/(e+240f);
  return coast+(0.04f-coast)*polarBlend(z);
 }
 public float warmth(float x,float z){return (1-polarBlend(z))*Math.clamp((sample(TEMP,x,z)+12)/44f,0f,1f);}
 public float humidity(float x,float z){return Math.clamp((sample(RAIN,x,z)-90)/1700f,0f,1f);}
}
