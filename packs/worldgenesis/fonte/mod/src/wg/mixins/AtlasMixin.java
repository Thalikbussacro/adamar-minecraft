package wg.mixins;
import wg.bridge.*;
import com.pandaismyname1.ultraterraforged.world.worldgen.heightmap.Heightmap;
import com.pandaismyname1.ultraterraforged.world.worldgen.cell.Cell;
import com.pandaismyname1.ultraterraforged.world.worldgen.biome.type.BiomeType;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

@Mixin(value=Heightmap.class,remap=false)
abstract class AtlasMixin {
 @Inject(method="applyContinent",at=@At("RETURN"),require=1,remap=false)
 private void wg$coast(Cell cell,float x,float z,CallbackInfo ci){
  Atlas map=WorldGenesis.MAP;
  if(map==null)return;
  cell.continentNoise=cell.continentEdge=map.continental(x,z);
 }
 @Inject(method="applyClimate",at=@At("RETURN"),require=1,remap=false)
 private void wg$climate(Cell cell,float x,float z,CallbackInfo ci){
  Atlas map=WorldGenesis.MAP;
  if(map==null)return;
  cell.regionTemperature=map.warmth(x,z);
  cell.regionMoisture=map.humidity(x,z);
  cell.biomeType=BiomeType.get(cell.regionTemperature,cell.regionMoisture);
  cell.temperature=cell.biomeType.getTemperature(cell.biomeRegionId);
  cell.moisture=cell.biomeType.getMoisture(cell.biomeRegionId);
 }
}
