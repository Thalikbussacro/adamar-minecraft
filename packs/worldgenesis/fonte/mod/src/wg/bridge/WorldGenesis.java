package wg.bridge;
import net.neoforged.fml.common.Mod;
import java.nio.file.Path;
import java.io.*;
@Mod("worldgenesis")
public final class WorldGenesis {
 public static final Atlas MAP=load();
 public WorldGenesis(){}
 private static Atlas load(){
  Path path=Path.of("config/worldgenesis/active.wga.gz");
  if(!java.nio.file.Files.exists(path)) {
   if(!Boolean.getBoolean("worldgenesis.experimental"))return null;
   path=Path.of("config/worldgenesis/active.wga");
  }
  try{
   var a=Atlas.read(path);
   System.getLogger("WorldGenesis").log(System.Logger.Level.INFO,"WGA3 seed="+a.seed+" dimensions="+a.w+"x"+a.h+" origin="+a.originX+","+a.originY+" elevation="+a.sample(Atlas.HEIGHT,0,0));
   return a;
  }catch(IOException e){throw new UncheckedIOException("WorldGenesis: invalid/missing active.wga",e);}
 }
}
