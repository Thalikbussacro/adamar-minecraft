# Sonda de mods (1.21.1, neoforge)

Consulta às plataformas, sem mexer no pack. Pedido em `sondas/pedido.txt`.
## Citados pelo dono

### `texto streams-reflowing`: Streams Reflowing

```
# Streams Reflowing
**Streams Reflowing weaves wonderful waterways to your Minecraft world. Streams follow terrain contours, flow downhill, pool into lakes at varying elevations, and drain all the way out to rivers and oceans oceans. Rivers now also get a consistent directional flow towards oceans. The first ever mod to bring realistic hydrology to ANY terrain, built for compatibility first, it works alongside ALL of your favorite world generation mods, into any landscape without conflict.**
 The mod is optimized for smooth creative-mode exploration on vanilla-based world generation, and smooth survival exploration while alongside heavy terrain-generation mods on the default quality preset. On heavily modded worlds or lower-end systems, consider lowering your quality preset or disabling flowing vanilla water for a smoother experience. 
_Streams Reflowing is not affiliated with or in any way derived from delvr's original Streams mod. It's built on entirely new mechanisms and design philosophy, the name is simply a nod to the spirit of that original creation._
***
## Primary Features:
### Terrain-Following Streams
 Streams carve their way through the world organically, reading elevation and terrain shape to produce waterways that feel like they actually belong. Stream generation is fully configurable, and can be disabled entirely if you only want the vanilla behavior tweaks. 
### Lakes and Ponds at Varying Elevations
 Lakes and ponds now generate at varying elevations, fitting naturally into the existing terrain, and providing realistic pools for streams to flow in and out of. In drier biomes a lake fills to a lower level (covering less ground), and a dryness-scaled share of basins stay dry altogether, so wet biomes keep full lakes while arid ones get shallow ponds and empty beds. 
### Rivers Drain to Oceans (optional)
 Any river (vanilla or modded) now has a directional flow that drains to nearby oceans when connected. Boats and items will bob downstream alongside fallen leaves and twigs. Can be disabled in config. 
### Organic Water Flow
 Vanilla Minecraft stops flowing water dead in its tracks the moment it hits a water source block. Streams Reflowing allows water to continue flowing over source blocks, preserving momentum and direction so elevation drops produce natural cascades rather than flat pools. This behavior is configurable and can be toggled off independently of other features. 
### World Gen Compatible
Designed for compatibility first, Streams Reflowing comes with no biome conflicts, no worldgen fights, just streams and lakes cleanly integrated with all of your favorite world-gen mods. Streams Reflowing is tested and proven to work with countless terrain mods, and has so far only been found incompatible with Terrain Diffusion and Tellus. 
***
## Detailed Feature List:
There's a lot more under the surface. Every one of these is configurable, and most can be toggled off entirely.
### Boat-Friendly Currents
 Navigating upstream shouldn't mean abandoning your boat. Boats can move against currents and ascend small waterfalls without being sunk, making waterway travel a genuine mode of exploration rather than a one-way trip. Can be turned off in the config. 
### Custom Banks: Biome-aware, datapack & config driven
 Streams get proper banks instead of bare stone. Each bank style is a set of rings running out from the water: the bed, the waterline, the bank, and an optional second bank ring. Ring sizes scale with the stream, so a wide river gets wide banks and a small brook gets narrow ones. Good defaults out of the box: gravel beds and grassy banks, sand in deserts and badlands, sandy beaches, and bare stone in mountains and cliffs (including Terralith's). Mix several blocks in a ring and they come out in natural patches. A style can also switch blocks where a stream is steep, fast, bending, near its mouth, or running flat for a long way. Pick styles by biome or biome tag, exclude the ones you don't want, or turn banks off for a biome. Add your own styles in the bank_styles config folder or ship them in a datapack. The folder includes a GUIDE.md and examples, and styles made for older versions still work. 
### Waterside Vegetation & Bank Features
 Bank plants: extra grass, ferns and flowers along the water, thinning out as you move away from it. You can set how dense they are. Native plants: near the water, the mod can re-run the biome's own plants and rocks, so the banks look like they belong: jungle undergrowth, desert shrubs, mountain boulders. Anything you don't want on the banks can be blacklisted (pumpkin patches are off by default). Scenery in the rings: a bank style can place things on any of its rings: seagrass and kelp on the bed, lily pads at the waterline, plants along the bank. Your own features: add reeds, bushes, fallen logs or even trees along the banks, by biome, from the config folder or a datapack. A style can also call them into one of its rings. 
### Whitewater, Spray & Particles
 Waterfalls churn. Falling water throws white spray and soft foam that scales with the height of the drop. Whitewater at the details: water flecks a little spray wherever it steps down even a single block, at the lip of every drop, and along seams where a stream meets a wall, a drop edge, still water, or a stream turning a different way. Froth appears naturally at bends and confluences. On vanilla water too: rivers, lakes, and vanilla waterfalls get the same treatment, not just the mod's own streams (toggle with particlesOnVanillaWater ). Distant waterfalls froth far past the ~16 blocks the game animates around you, out to a configurable range, with level-of-detail so faraway falls stay cheap. Gentle surface bubbles drift on calm water. 
### Floating Debris
 Small leaves (tinted to the local foliage colour) and the occasional forked wooden twig drift downstream with the current, lying flat on the water: a subtle touch of life on the surface. Uses the mod's own textures, so it shows on every supported version. Toggle with streamDebris . 
### Rebiome Streams as Rivers (disabled by default)
 Turn on rebiomeStreams and carved streams are stamped as minecraft:river after they generate so they read as rivers for water colour, fish/mob spawns, and ambience . It runs as the very last worldgen step, so it never changes what the surrounding biome placed. New chunks only. 
### Deeply Configurable
 Every feature can be toggled or tuned: flow, boats, vegetation, particles, debris, banks, the works. Quality presets from Potato to Max (see below). Settings are split into a worldgen/gameplay file and a client rendering file, so dedicated servers never load the client one. Fine dials for wetness (how much water the land carries), stream width and meander, appearance, and performance. 
***
## Performance & World Generation
**_If you have any issues with performance or compatibility, please take a look at our configuration file. The mod is highly configurable and designed to flex to fit any machine or modpack._**
### First Load
 On the default performance settings when creating a new world, Streams Reflowing needs to query terrain height across the spawn area before it can place streams. During this process, the loading bar may appear stuck at 0% for a minute . This is completely normal. Once the world opens for the first time, you may notice initially slow chunk loading while height data is queried. This is also normal and will resolve after the first couple minutes of playtime. 
### Traveling Through Unexplored Areas
 Players moving quickly through unvisited regions may encounter unrendered chunks while the mod catches up with terrain queries. Slowing down or pausing in place will allow chunks to finish generating. For the smoothest experience, we strongly recommend pregenerating your world with Chunky before playing. Or try lowering your performance preset in the config if you run into hitches. 
### Quality Presets
 Streams Reflowing includes quality/terrain accuracy presets in the config ranging from Potato to Max . These control how accurately streams follow natural terrain waterflows and how far watersheds extend across the landscape. If you plan to pregen your world with Chunky, consider bumping up your quality preset. You'll get streams that trace the terrain's natural waterflows much more faithfully, with no runtime cost once generation is complete. 
***
## Compatibility
Streams Reflowing is standalone, requires no dependencies, and is built to drop into any pack alongside other world-generation mods without biome or worldgen conflicts. It integrates with Sable, Create, and many other great mods.
***
_Found a bug or have a suggestion? Use the **Issues** tab above._
_Want to include this in a modpack hosted somewhere other than Curseforge or Modrinth? DO IT! You can add this to any modpack, anywhere._
https://discord.gg/Z7srzPjvmK
```

### `texto weather-glass`: Weather Glass

```
> **Rain** · **Snow & frost** · **Dust storms** · **Breath on the glass** · Minecraft pixel art · Client side
**Weather Glass** makes the weather show on your windows. When it rains, raindrops land on the outside of the glass, merge and run down leaving a wet trail. When it snows, frost creeps in from the edges of the window, snowflakes stick to the glass and snow piles up at the bottom. After a storm in the desert, sand settles along the frame. Get close to a frosted window and your breath fogs it up. All in pixel art that fits right into Minecraft.
## New in 0.5.0
For Minecraft 26.3 and 1.21.1, on Fabric and NeoForge.
- **Vanilla detail**: rain, snow and dust can now be drawn at 16 pixels per block, the same as Minecraft's own textures, and that is the new default. The setting is called **Detail**: Vanilla (16x), Detailed (32x) or Very detailed (64x).
- **Dust storms** (beta): when a storm passes over a dry biome, sand settles on your windows. Red sand in the badlands.
- **Particle Rain compatibility** (beta): the drops and the sand on your windows follow Particle Rain's wind, and its rain streaks stay off the glass.
- **Drops cross the edges between glass blocks**: on wide and tall windows they run on into the next block.
- **A tidier settings screen**: the same rows for rain, snow and dust, plain dark previews, beta features marked.
- **Lighter**: windows far away stand still, and nothing is drawn when the weather is clear and the glass is dry.
## Rain
- Drops of mixed sizes land on the side of the glass the rain reaches. When they get heavy they run down in jerks, pick up the drops in their way and leave a trail as wide as they are.
- A drop running out of a block goes on into the next one, sideways and down, so big windows read as one pane of glass.
- Glass under a short canopy (1-2 blocks) still gets wet, because rain falls at a slant. Under a deep porch it stays dry.
- After the rain the glass dries in about half a minute.
- Two styles: **Drops** (default) or **Streaks**, thin trickles running down.
## Snow and frost
- In cold biomes (and high up in the mountains) frost grows in from the edges of the window, thicker in the corners. It grows more at night and while it snows, and slowly thaws again.
- Snowflakes stick to the glass while it snows and go one by one when it stops.
- Snow piles up at the bottom of the window, on the outside, heaped in the corners.
- Frost on the inside too, on windows that face the outside; it can be switched off.
## Bre
```

## Ar

### `texto particular-reforged`: Particular ✨ Reforged

```
Particular is a mod that enhances Minecraft's ambience with many hand-crafted visual effects. Support on Discord ! ⚠️ 1.20.1 and before, the mod is required on server ⚠️ 
## Visual Effects
### 3D water splashes
Anything that falls into water throws up a splash in the color of that water. Wider entities make wider splashes, and taller falls make taller ones.
### Waterfall cascades
Foam builds up where falling water lands on source water at least 2 blocks deep with an open side. The taller the fall and the more open sides, the bigger the cascade, with a soft mist drifting off its base.
### Rainbows
A double rainbow appears opposite the sun when rain stops during the day. It stays where it formed and fades out after a few minutes.
### Fireflies
Fireflies come out at dusk around flowers and tall grass in warm biomes, in different numbers every evening.
### Pollen and spores
Flowers release drifting pollen during the day. Moss and mushrooms release spores, and lush caves are full of them.
### Falling leaves
Every leaves block drops its own leaf, each with its own way of falling. Leaves make ripples when they land on water.
### Leaf snow
Snow-covered leaves shed clumps of snow that break into powder, more often while it is snowing.
### Cold breath
Players and mobs breathe visibly in cold biomes and at high altitude. Sprinting makes them breathe faster.
### Footstep dust
Sprinting or landing on sand, dirt, gravel or snow kicks up dust in the color of the ground, in place of the vanilla block chips.
### Tumbling bushes
Dead bushes roll and bounce across deserts, more often during storms.
### Embers
Campfires give off glowing embers, blue for soul campfires. Lit furnaces, blast furnaces and smokers spit sparks.
### Cave dust
Dust hangs in the air underground, thicker the deeper you go and the less sunlight reaches you.
### Chest and barrel bubbles
Chests and barrels opened underwater release bubbles, tinted green for ender chests. Put soul sand under a chest and it opens by itself to let bubbles out.
### And more
* Screen shake from explosions, Warden roars and sonic booms, Ravager roars and the Ender Dragon
* Popping bubbles
* Ripples from rain and water drips
* Cake eating particles
* Emissive lava drips
## Configuration
Every effect can be turned off on its own in the config, and you can choose which biomes should not spawn cave dust.
If another mod or resource pack already adds one of these effects, turn ours off to avoid seeing it twice.
## Supported Mods
Custom falling leaves for:
* Traverse
* Regions Unexplored
* Wilder Wild
## Supported Languages
* Canadian English (Voxxin)
* Canadian French (Voxxin)
* Chinese Simplified (KlainsX)
* European French (Voxxin)
* Mexican Spanish (cerealconjugo)
* Russian (Alexander317)
## Disclaimers
Port of the Fabric version.
Effective is a similar but unrelated mod that's available for older versions and Built for Quilt™, so send them some love!
If you'd like to support me and the development of my mods, I recommend trying out BisectHosting. Use code "project8gbderam" to get 25% off your first month of a gaming server for new customers. They offer 24/7 support and lightning-fast response times, ensuring you're 
```

### `texto subtle-effects`: Subtle Effects

```
### **📘 Description**
Adding many new subtle details through particles and a few sounds. All of which can be toggled, and some can be further customized. The mod also comes with built-in particle culling and a particle render distance. This mod was designed to be mainly client-sided, but there are a few features that require server access to work, see the FAQ for more details.
**✨ Some Key Features**
- Particle culling
- Particle render distance
- Fire-related blocks (fire, campfires, candles, torches, etc) have sparks
- Villagers and players snore and have Z particles
- Slimes leave a trail of slime
- Glowstone and redstone blocks emit dust particles
- Allay and Vexes emit magic
- Shearing a sheep drops fluff
- Burning entities have sparks, smoke, and flames
- Vanilla smoke has been replaced with updated textures similar to campfire smoke
- Players with 3 hearts or less have a heartbeat
- Players with 3 hunger or less have stomach growling
- Wearing a mob head will apply the spectator shader for that mob (currently only for the creeper head and Enderman head from Supplemenaries)
- Players and a few mobs have running dust clouds
- Mobs have dust clouds when they hit the ground
- And much more...
A full list of features can be found on the wiki.
Requires Fzzy Config.
 📜 Terms of Use 
**You may**
✅ Use this mod as a reference to understand and or create something of your own, as long as it is not a copy or recreation
✅ Use this mod in modpacks with credit and one or more links to any of the project pages*
✅ Edit for personal use
✅ Use this mod for/in YouTube videos or streams with credit and one or more links to any of the project pages*
✅ Create resource packs, data packs, and addon mods for this mod
**You may not**
❌ Reupload/publish this mod to any website without explicit permission from me and one or more links
to any of the project pages*
❌ Redistribute edited or unedited assets** from this mod without permission from me and credit
❌ Scan this project in any way, including but not limited to, the GitHub repository/project, the mod files (the .jar files),
the code or the assets**, regardless of whether it's a local LLM or not, whether it's for training or not, whether it's to find/fix
an issue or not, if an issue is encountered that you are unable to fix, please make an issue on GitHub or ask for help in my Discord server. The log files generated by the game are excluded from this.
\* Project pages include CurseForge, Modrinth, Planet Minecraft, GitHub
\** Assets include logos, banners, textures, models, sounds, etc
---
### 📚 F.A.Q
**Q:** Can *{XYZ}* feature be disabled?
**A:** Yes, all features can be disabled in the config menu. If you find that a feature/change cannot be disabled, please report it as a bug
**Q:** How to disable Dust Clouds?
**A:** The configs for dust clouds are located in the `Entities/Dust Clouds` config section
**Q:** How to disable dropped item particles?
**A:** The configs for dropped item particles are located in the `Items/Item Rarity` config section and can be disabled by changing `Particle Display Type` to `OFF`
**Q:** Will you support Forge?
**A:** Absolutely not, Forge 1.20.1 is the only version I will support Forge on.
**Q:** What game environment does the mod run in?
**A:** The mod was designed to run client side, however, some extra features and details only work if the mod is also installed on the server. If installed on the server, all clients, including those running on LAN servers, will need the mod installed to join. For a list of features that require server access, visit the wiki.
Note: Forg
```

### `texto particle-rain`: Particle Rain

```
**Particle Rain** replaces the default weather with prettier particle effects, and adds some additional fog, wind, and sandstorm weather effects. You can disable, add, or customise weather effects with the in-game config menu.
Fabric versions require Fabric API.
For **config**, use command `/particlerain` or your loader's mod list menu
For common **mod compatibility** issues, see here.
Video: (outdated, see gallery instead) 
https://www.youtube-nocookie.com/embed/oan4xH5RvH0
### Rain Particles
Falls at an angle, blown by wind.
During stormy weather the wind is stronger and the rain looks more dense.
### Snow Particles
Rotate slowly as they fall. Not strongly affected by wind, retaining the serene quality of Vanilla's snow whlie being less visually cluttered. Has a heavy variant during storms just like rain.
### Sandstorms
Dust and shrubs blow through deserts and other dry biomes.
Dust matches the color of the block below, allowing for a range of biomes to be supported without additional configuration, including ones added by other mods.
### Fog
Appears in biomes tagged as `#c:is_spooky` / `#c:is_wet`. This is configurable.
Sometimes fog will appear after rain. This too is configurable.
### Water Ripples
Appears when rain falls onto water. Will match the resolution of your resource pack.
### Water Streaks
Appears when rain hits a wall made of a hard material. (can be configured to appear on any block)
### Biome Tint
Modded biomes that have a strong tint will also affect rain and other water particles.
### Configuration & Custom Effects
You can create all kinds of atmospheric particle effects for specific blocks and biomes or edit the existing effects using the built in configuration menu.
Access the menu via the command `/particlerain` or through the mod menu.
### ~~Puddles~~
Puddles feature has been moved to its own mod: https://modrinth.com/mod/puddles-floods/
 Mod compatibility notes 
 Name 
 Issue 
 Solution 
 Async Particles 
 [usually compatible] 
 Please make sure you are using the latest version of async particles 
 Shader packs 
 Shader pack support is dependent on the individual shader pack. Iris does not support PBR on particles. 
 The recommended shader pack is BSL (toon) or Photon (realistic). Rain's blue tint can be toggled in Particle Rain's compatibility settings. 
 Serene Seasons & similar mods 
 Rain in deserts 
 This is typically a feature of mods that add seasons, not a bug or incompatibility. 
 Particull 
 Weather effects missing 
 ¯\_(ツ)_/¯ Remove Particull 
 Particle Core 
 Flickering or disappearing effects 
 In particle core's con
```

### `texto wakes-reforged`: Wakes Reforged

```
Wakes aims to add simple wakes that fit the spirit of vanilla
This is a port of the Fabric version by Goby56
Support in Discord !
If you'd like to support me and the development of my mods, I recommend trying out BisectHosting. Use code "project8gbderam" to get 25% off your first month of a gaming server for new customers. They offer 24/7 support and lightning-fast response times, ensuring you're in great hands and providing exceptional assistance for all your gaming needs. https://www.bisecthosting.com/project8gbderam
Bisect
```

### `texto cosy-critters`: Cosy Critters & Creepy Crawlies

```
Adds adorable and abstruse atmospheric animals, accentuating aesthetics.
A client mod. Does not need to be installed on the server.
All effects can be individually disabled or configured: use command `/cosycritters` or the mod list menu.
### Birds
Birds flock together in the sky and occasionally land on blocks, favoring locations high up.
Birds will take off and scatter when disturbed by a nearby entity such as a vehicle, mob, or projectile.
### Tiny Spiders
Appear from within **cobwebs**, crawling out along the walls, floors, and ceilings.
### Moths
Attracted to lights. Will surround any **light emitting block** left exposed to the sky.
### The Hat Man
sleep paralysis demon easter egg - disabled by default
#### Additional Links
- discord
- update notes
- issue tracker
```

### `texto footsteps-trail`: Footsteps Trail

```
👉 Click the banner or [[start here]](https://godlike.host/blue_print) to get going.
Use code BLUE40 and unlock your 40% discount instantly.
# 👣 Footsteps Trail
A lightweight, client-side mod that leaves fading footprints behind you as you explore. Find your way out of a cave, retrace a route through a dense forest, or just enjoy watching your tracks sink into sand and snow.
## ✨ Footprint Types
| Type | What it looks like |
| --- | --- |
| **Terrain** *(default)* | Footprints are pressed into the ground itself as pixel style boot prints that match the block's texture. Sand, snow and mud take deep prints, grass and dirt compact, stone and wood only scuff, carpets dent, and slime and honey squish and spring back. |
| **Surface** | Footprints are drawn on top of the block, tinted by what you walk on, which also decides how long they last. Pick the shape (default, shoe, drag or arrow) and add an optional glow. |
## 🧭 Trail Behaviour
- **Expire by time and steps (default, `combined` mode)**: a footprint disappears once it is older than 1–300 seconds (default 60) or is more than 1–500 footprints back (default 50), whichever comes first. You can also expire by time only or steps only.
- **Natural walking**: footprints face the way you walk and alternate left and right feet. Sprinting lengthens your stride.
- **Stealth**: no footprints while sneaking (on by default).
- **Hard-surface scuffs**: faint dust marks on stone and planks, can be turned off.
- **Follows the world**: break the block under a footprint and the footprint goes with it.
- **Render distance**: footprints farther than 48 blocks are skipped (adjustable from 8 to 256).
## ⚙️ Settings
- **Settings screen** for every option: open it from **Mod Menu** on Fabric, or from the **Mods** list on Forge and NeoForge.
- **T
```

### `texto rustling-leaves`: Rustling Leaves

```
Leaves fall from the trees, lie on the ground and blow around in the wind. 
 Every tree drops its own leaves: oaks and birches go yellow and red, spruces shed needles, cherries drop petals. The leaves pile up on the ground, float on water and fly off with every gust. The mod only runs on your side, so it works on any server. 
 Thousands of leaves at once &nbsp;&middot;&nbsp; Every tree , modded ones too &nbsp;&middot;&nbsp; No blocks or items , nothing to install on the server 
 On the water 
 Leaves that land on a lake stay afloat and drift with the current. They gather into little rafts by the shore, soak through and slowly sink. 
 Under the spruces 
 Conifers shed needles instead of leaves, and much less often. Under old spruces the ground is rusty with them. 
 Cherry blossom 
 Cherry trees drop petals, and a gust carries them through the whole grove. With Serene Seasons the blossom falls in spring and the leaves in autumn. 
 Piles, rakes and wind 
 Walk through a pile and the leaves scatter, jump into one and they fly up. Sneak with a hoe or a shovel to rake them into a heap. Squalls strip the trees, whirlwinds wander over open ground, and a wind charge blows the leaves away in a ring. 
 Getting started 
 Put the mod into the mods folder of your game. It adds no blocks or items, so you can join any server with it. On Fabric (Minecraft 1.20.1) it also needs Fabric API and Forge Config API Port . On a server it is optional: there it only tells the players nearby where someone rakes. The config screen sets everything from the number of leaves to the wind, and /rustlingleaves fallrate &lt;value&gt; changes how thickly the leaves fall right in game. Under Trees (or /rustlingleaves trees ) every tree gets its own leaves: maple, oak, ginkgo or willow shapes, its own colours, weight, glide and how long they lie, or none at all. 
 Works with 
 More mods by Pocky 
 Made by Pocky . Falling leaf and petal sprites are adapted from newer Minecraft versions, the needles, maple, oak, ginkgo and willow leaves, piles and logo are made for this mod. Sounds are CC0 field recordings from Freesound (authors listed on GitHub). Source on GitHub (MIT).
```

### `texto puddles-floods`: Puddles & Floods

```
**Puddles & Floods** adds a detailed puddle block that can appear during rain or after various fluid interactions.
Requires **Fabric API** (or forgified fabric api on neoforge).
For **config**, use command `/puddleflood` or your loader's mod list menu.
Puddles will appear:
- on the ground during rain
- below dripping blocks
- after water flows over a block
- when a splash potion hits a block
- after a filled cauldron is broken
- when snow melts
Puddles from block interactions (broken cauldrons, flowing water, melting snow) will only appear if the mod is installed on the server. The other features will function on your client even if you're playing on a server that doesn't have the mod.
Puddles are non-destructive and will **not** wash away redstone or break blocks.
Stepping in a puddle will make a small splash sound.
In low-lying areas like rivers, valleys, and coasts, puddles can combine to create floods.
## Config
Access the in-game config menu with the command `/puddleflood` or through your loader's mod list menu.
You can:
- Enable or disable each feature of the mod
- set puddle coverage amount for rain and during storms
- set the range puddles spawn in around the player
- set speed at which puddles collect and evaporate
- toggle the usage of shader pack water on puddles
## Mod Compatibility Q&A
### Shader pack support
Only Iris/Oculus is supported. The recommended shader pack is Complementary.
### How to fix puddles waving into the ground with some shader packs
Depending 
```

## Som

### `texto the-sound-of-walking`: The Sound Of Walking (A.K.A. Presence Footsteps Lite)

```
# The Sound of Walking (A.K.A. Presence Footsteps Lite)
A fork of Presence Footsteps, originally created by Hurricaaane (Ha3) and later maintained by Sollace.
---
The Sound of Walking adds custom footstep sounds for players and mobs in Minecraft. What you hear changes with the surface underfoot.
Supported Minecraft versions: 1.21.1, 1.21.11, 26.1, 26.2, and 26.3, on both Fabric and NeoForge.
Minecraft 26.4 is supported on Fabric only, since NeoForge does not support it yet.
---
- Wooden chests are creaky and old.
- Stone is dusty and rough.
- Piston heads sound like wood, whilst their bodies are stone,
- Cake sounds like you might destroy it if you step in the frosting!
- Tall grass and bristles make a dry, rustling sound as you step through them.
- Magma sounds like it's literally cooking your soles!
---
Not only that, but the latest version includes step sounds for certain non-block entities:
---
Shulkers make the same creaky box noises as Shulker boxes, boats sound like wood, and armour stands creak and produce a stone stepping sound as you walk on their stone slab base.
 ---
## Sound Packs
The Sound of Walking is **fully customisable** with resource packs. The mod by default includes a pack with its own sounds
and material mappings for the vanilla blocks, however if you don't like those sounds or want to use your own, this pack can be turned off
or used together with packs from the community.
Note that you need **at least one** sounds pack enabled for the mod to function.
Presence Footsteps packs can still work. Within a pack, usable `the_sound_of_walking` resources take priority over the upstream equivalents, so adapting a Presence Footsteps pack only requires overriding the broken ones via `the_sound_of_walking` resources.
## Mod Support
The Sound of Walking infer
```

### `texto cool-rain-reforged`: Cool Rain Reforged

```
This mod adds dynamic sounds to blocks during rain fall. It currently supports sounds for the following:
- Rain on glass
- Rain on water
- Rain on lava / magma
- Rain on foliage
- Rain on metal blocks
- Rain on wool The sounds will change i volume depending on how far you are from the blocks, and the sounds will change dependant on the blocks surrounding you.
**THIS VERSION HAS SUPPORT FOR FORGE TAGS, I CAN ADD MORE TAGS IF SUGGESTED**
** **
This is a port of the Fabric version by JaizYT with his permission:
If you'd like to support me and the development of my mods, I recommend trying out BisectHosting. Use code "project8gbderam" to get 25% off your first month of a gaming server for new customers. They offer 24/7 support and lightning-fast response times, ensuring you're in great hands and providing exceptional assistance for all your gaming needs. https://www.bisecthosting.com/project8gbderam
```

### `texto ambientsounds`: AmbientSounds

```
**Requires CreativeCore**
Adds a rich ambience to the minecraft world. It supports custom engines and works well with mods world gen mods.
Use /cmdclientconfig to access the config menu.
Use /ambient-debug to see which sounds are playing (especially provide this information if you run into any issues)
Use the promo code teamcreative to get 25% off the first month on any of the gaming servers!
```

### `texto sound-physics-remastered`: Sound Physics Remastered

```
# Sound Physics Remastered
> This is a fork of Sound Physics Fabric by vlad2305m which is a fork of Sound Physics by Sonic Ether.
A Minecraft mod that provides realistic sound attenuation, reverberation, and absorption through blocks.
Optimized for the use with Simple Voice Chat 2.X.X.
### Requirements
This mod does not require any dependencies, but it is recommended to use the following:
**Fabric**
- ModMenu
- ClothConfig
**Forge**
- ClothConfig
---
### Changes to the Original Mod
**Improvements**
- Improved sound processing performance by a factor of 10
- Optimized for Simple Voice Chat
- Ported the mod to Forge
- Improved configuration UI
- Made Cloth Config optional
- Tweaked default config values
- Added reflectivity to the config GUI
- Added occlusion variation
- Added block occlusion factor config
- Added debug sound bounce rendering
- Added debug sound occlusion rendering
**Bugfixes**
- Fixed sounds not bouncing more than once
- Fixed sound bouncing using an excessive amount of performance, despite not working at all
- Fixed direction evaluation not taking sound source and primary bounces into account
- Fixed sound allowance not working for `/playsound` command
- Fixed unmapped field names in the reflectivity config
- Fixed sound processing using player position instead of camera position
```

### `mr reactive-music`: Reactive Music

- Refactors Minecraft's music to be dynamic and reactive, including new fantasy and celtic tracks to give an air of adventure.
- Licença: GPL-3.0-only. Cliente: required. Servidor: unsupported. Downloads: 7749264. Atualizado: 2026-07-29.
- Código: https://github.com/CircuitLord/AdventureRedefined
- Versões para 1.21.1 neoforge: 4. Estável mais nova: 1.3.5+1.21.1-neoforge.
  - `1.3.5+1.21.1-neoforge` (release, 2026-07-29, reactivemusic-neoforge-1.3.5+1.21.1.jar, 281.2 MB). Dependências: nenhuma declarada.
  - `1.3.4+1.21.1-neoforge` (release, 2026-06-17, reactivemusic-neoforge-1.3.4+1.21.1.jar, 281.2 MB). Dependências: nenhuma declarada.
  - `1.3.1+1.21.1-neoforge` (release, 2026-05-18, reactivemusic-neoforge-1.3.1+1.21.1.jar, 281.0 MB). Dependências: required `yacl`.

## Luz e céu

### `mr swinging-lanterns`: Swinging Lanterns & More

- Adds configurable, interactable swinging physics to Minecraft lanterns, bells, hanging signs, chains and banners with dynamic wind and rain effects. Compatible with Create, Sable and vanilla servers.
- Licença: LicenseRef-All-Rights-Reserved. Cliente: required. Servidor: unsupported. Downloads: 1023927. Atualizado: 2026-12-28.
- Código: não informado
- Versões para 1.21.1 neoforge: 16. Estável mais nova: 1.21.1-2.3.0.
  - `1.21.1-2.3.0` (release, 2026-12-28, swinginglanterns-neoforge-1.21.1-2.3.0.jar, 2.3 MB). Dependências: nenhuma declarada.
  - `1.21.1-2.2.1` (release, 2026-12-25, swinginglanterns-neoforge-1.21.1-2.2.1.jar, 2.1 MB). Dependências: nenhuma declarada.
  - `1.21.1-2.2.0` (release, 2026-12-21, swinginglanterns-neoforge-1.21.1-2.2.0.jar, 2.1 MB). Dependências: nenhuma declarada.

### `texto swinging-lanterns`: Swinging Lanterns & More

```
Swinging Lanterns adds subtle movement to Minecraft lanterns, chains, bells, hanging signs and banners , 
making builds feel more dynamic and alive. Now with physics! 
 Client-side - works also on vanilla servers! 
 Support me 
&nbsp;•&nbsp;
 Report bugs / Suggestions 
## Everything swings!
 Thunderstorms hit different 🌧️ 
- **Vanilla and modded lanterns**
- **Chains, bells and hanging signs**
- **Banners**
- **Weather-aware movement** Rain and thunder increase the intensity for a more immersive animation
- **With Physics**
- **Optimized**
 Now also with banners! 
## Everything is interactable!
 Everything is interactable! 
- **Hit them.** A left click swings them. Knockback weapons hit
 harder!
- **Walk into them.** Running into them shoves them aside!
- **Shoot them.** With arrows, snowballs, eggs and more!
- **Blow them up.** TNT, creepers, wind charges and ghast fireballs send a shockwave that
 pushes everything away from the blast.
- **In multiplayer**, you can see other players' hits and their bumps.
- **Fully customizable and optional** Tweak it to your liking, or disable it entirely using the mod menu or the json config file.
 They dynamically swing on Create, Sable and Valkyrien Skies contraptions! 
## Features
- **Weather-aware movement** 
 Rain and thunder increase the intensity for a more immersive animation
- Physics that reacts to hits, players, projectiles and explosions
- **Lightweight & performance-friendly** 
- **Visual-only enhancement** 
 Designed to improve ambience without changing gameplay in a client side mod! (works with vanilla servers)
- **Supports resource packs**
- **Configurable in-game (Mod Menu) or via json**
- **No shaders needed**
- **Compatible with third party mods**
---
 Lanterns gently sway, adding life and movement to your builds. 
## Compatibility
- Works alongside most client-side performance mods: **Sodium**, **Embeddium**, **VulkanMod**
- **Shaders**
- **Create**
- **Sable**
- **Valkyrien Skies**
- **Supplementaries** and *
```

### `texto stellarview`: Stellar View

```
Stellar View helps your sky look just a bit better while keeping the Vanilla feeling.
This mod is purely Client-side and **does not** need to be installed on a Server to work. Which also means it **will not** physically change anything on the server-side and all changes it does make are purely visual.
If you want to use this mod with any shaderpacks, you must set the ***Static Sky*** config option to *True*!!!
For those of you who like to play on 1.12.2, some cool person made an unofficial 1.12.2 Stellar View backport.
**Current Features**
- **Milky Way Galaxy**
- **Brighter Stars**
- **Independent Moon movement**
- **Light interference (Stars appear dimmer if you're standing near a light source)**
- **Location-based Sky rotation**
- **Supernovae**
- **Shooting Stars**
- **Meteor Showers**
- **Custom Skybox support**
- **Planets and apparent retrograde planetary motion**
- **Can be used as a dependency for other mods**
**Planned Features**
- **Sky events (Aurora Borealis, Comets)**
```

### `texto true-darkness-biomes`: True Darkness Biomes

```
# Fork to 1.20.1+
This is an unofficial Fork of the Original True Darkness Mod by GrondagTheBarbarian. 
The Original Mod can be found here: https://modrinth.com/mod/true-darkness
This was made because the other Fork for Forge 1.20.1 was not Open Source, otherwise this wouldve probably been a Mixin Mod and not a complete Fork.
If you dont need the Biome Support and dont need a Version above 1.20.1 and dont care about Open Source you should probably pick the other Fork found here because im quite inexperienced with Minecraft Modding and their Version is likely to be better: https://modrinth.com/mod/true-darkness-forge-updated-fork
Future Updates above 1.20.1 will only be on Neoforge
# Biome Support
This Mod allows you to define biomes in which there should be no True Darkness, or if you so desire invert the behavior and define which biomes should have exlusively True Darkness.
This mod largely came to be from the "incompatiblity" between True Darkness and AlexsCaves, especially the Primordial Caves, which otherwise would be completely dark. However you can also add other biomes like the lush caves to the exclusion list. 
# Add your Own Biomes
The Mod allows any kind of biome to be added so long as they conform to minecrafts standard biome naming. Simply add the biomes to the "darkness-biomes.json" which should generate after the first time you open a world.
This is how a simple config would look:
> {"Biomes":["minecraft:lush_caves","alexscaves:primordial_caves"]}
# Issues
If you encounter any issues report them on my Github
```

### `texto sodium-dynamic-lights`: Sodium Dynamic Lights

```
An unofficial Forge/multiloader port of LambDynamicLights that integrates with Sodium and Embeddium.
You may also enjoy Sodium/Embeddium Extras
```

### `mr firelight`: Firelight

- Torches, lanterns, candles, campfires and fire cast light that flickers like real flames, with no frame rate cost. Client-side only.
- Licença: MIT. Cliente: required. Servidor: unsupported. Downloads: 2508. Atualizado: 2026-12-22.
- Código: não informado
- Versões para 1.21.1 neoforge: 2. Estável mais nova: neoforge-1.0.4+mc1.21-1.21.1.
  - `neoforge-1.0.4+mc1.21-1.21.1` (release, 2026-12-22, firelight-neoforge-1.0.4+mc1.21-1.21.1.jar, 0.1 MB). Dependências: nenhuma declarada.
  - `neoforge-1.0.3+mc1.21-1.21.1` (release, 2026-12-11, firelight-neoforge-1.0.3+mc1.21-1.21.1.jar, 0.1 MB). Dependências: nenhuma declarada.

### `texto firelight`: Firelight

```
# Firelight
Flickering firelight for Minecraft. Torches, lanterns, candles, campfires and fire make the light around them dip and flare softly, each flame on its own rhythm.
Firelight is a small client-side mod for Fabric, NeoForge and Forge. Nothing needs to be installed on the server, and Fabric API is not needed. It works with Sodium and Embeddium.
Compatible with Iris and Oculus shaders.
## What flickers
* **Torches** - torches, soul torches, copper torches and wall torches.
* **Lanterns** - lanterns and jack o'lanterns. Their glass keeps the flicker calm.
* **Candles** - lit candles and candle cakes.
* **Campfires and fire** - these flicker the most.
* **Furnaces** - lit furnaces, smokers and blast furnaces glow with a slow pulse.
Every flame has its own rhythm, so two torches side by side never flicker in step.
## Built to stay fast
The flicker runs in the terrain shader, so no chunks are ever rebuilt when the light changes. There is no measurable frame rate cost.
## Supported versions
| Loader | Minecraft versions |
| -------- | ------------------------------ |
| Fabric | 1.18.2, 1.19 to 26.4 |
| NeoForge | 1.21 to 26.4 |
| Forge | 1.16.5, 1.18.2, 1.19.2, 1.20.1 |
## Install
**Fabric:** put the Fabric Firelight jar for your version in your `mods` folder. Add Mod Menu to get the settings screen (_Mods > Firelight > Configure_).
**NeoForge and Forge:** put the Firelight jar for your loader and version in your `mods` folder. No other mods are needed. The settings screen is in _Mods > Firelight > Config_.
## Settings
| Setting | Range | Default | What it does |
| -------------------- | ---------- | ------- | ------------------------------------------------ |
| Firelight | on / off | on | Turn all flicker on or off |
| Flicker Strength | 10% - 300% | 100% | How much t
```

### `texto better-clouds`: Better Clouds

```
# 
> *"Beautiful clouds in touch with the vanilla style"*
**Please, feel free to report any issues**
---
Better Clouds adds volumetric clouds to Minecraft, in a simple, blocky style that matches the rest of the game.
Often, shaders and resource packs add hyper-realistic clouds to the game, which look good but don't match with
Minecraft's style. This mod aims to fix that, adding volumetric, multi-layered clouds that don't clash with the style of
Minecraft.
## Features
- Adds simple volumetric clouds that doesn't clash with the style of the rest of the game.
- Cloud appearance is highly customizable; practically every option can be changed. Go wild!
- Built-in shader presets to make the clouds look good. Supports Complementary, BSL, Chocapic, Kappa, Rethinking Voxels,
 and Solas.
- Cloud generation is customizable via resource packs.
- Built-in compatibility with visual mods, such as Distant Horizons, Iris, Serene Seasons, and more!
- Performs just as well or potentially even better than vanilla cloud rendering.
- Available for Fabric and NeoForge.
## Download
Download Better Clouds on Modrinth
## Contributions
Thanks to everyone who has contributed to the project! 
See the full list here.
## Wiki
The wiki documents every setting, explains how to create presets, and includes a list of compatible shaders. 
Read it here.
## License
This software is licensed under MPL 2.0. 
The assets, except for the logo, are under CC BY-SA.
### Restrictions on Name and Logo use
I **do not grant permission** for the use of the name "Better Clouds" or its logo for publication of derivative works. 
Derivative works **must have a clearly distinct name and logo** to avoid confusion with the official "Better Clouds".
#### Examples
- "Better Clouds Forge", is too similar and can be confused as an official publication for Forge.
- "Better Clouds Reforged", this is fine, as "Reforged" is a common term for unofficial ports to Forge.
- "Better Clouds (Unofficial)", if this is where your imaginati
```

### `texto auroras`: Auroras

```
This mod enhances the game’s visual experience and setting, by introducing stunning auroras.
The auroras light up the night sky with vibrant colors, adding a magical and immersive atmosphere to your Minecraft world. The mod works as-is, without the need of any shaders mod or the like, and thus works out of the box in Vanilla. However, the mod is compatible with and has also been designed to work seamlessly with TerraFirmaCraft, a total conversion mod that overhauls Minecraft’s survival mode to create a more realistic and challenging experience. Additionally there has been added explicit compatibility with the Aether -- a beautiful mod to add auroras to!
The auroras typically appear as dynamic patterns of light that can take the form of curtains, rays, spirals, or flickers. The colors can range from green and yellow to red, blue, and violet. The lights often shift and change shape, resembling softly blowing curtains. The auroras are usually visible in high-latitude regions around the Arctic and Antarctic Circles.
Many elements and parameters of the auroras can be tweaked from the configs, such as wave frequency, amplitude, colors and more.
By default, for the overworld, **the equato
```

### `mr celestia-sky`: Celestia: Shooting Stars

- Celestia adds synchronized meteor showers to the Overworld. The server calculates the trajectory and appearance so all players see the exact same streak at the same time.
- Licença: MIT. Cliente: optional. Servidor: optional. Downloads: 21317. Atualizado: 2026-12-25.
- Código: não informado
- Versões para 1.21.1 neoforge: 2. Estável mais nova: celestia-neoforge-1.21.1-1.2.5.
  - `celestia-neoforge-1.21.1-1.2.5` (release, 2026-12-14, celestia-neoforge-1.21.1-1.2.5.jar, 1.5 MB). Dependências: nenhuma declarada.
  - `celestia-neoforge-1.21.1-1.2.4` (release, 2026-09-10, celestia-neoforge-1.21.1-1.2.4.jar, 1.4 MB). Dependências: optional `modmenu`.

### `texto atmospherics`: ATMOSPHERICS

```
## 📁All presets are saved in a folder -`minecraft/config/ambientfog`
compatible with **"ModMenu"** (but not recommended for use, as there is a hotkey `"B"` for convenience)
----------------------------------------------------------------------------------------------
 ✏️Features in text form 
- ✨Real-time per-biome customization for fog, sky, clouds, and haze
- 🔄Smooth transitions between biomes
- ☄️Falling comets customization
- 🌙Separate day and night atmosphere settings
- ⭐Star customization
- ☁️Story Mode Clouds
- ⚙️Dedicated settings menu for Story Mode Clouds
- ☁️Solid clouds without shading
- 🧭User-friendly menu with real-time viewing
- 📊Live info panel
- 📚Preset library
- ✏️Settings copy editor
- 🌌Biome teleport menu for easier setup
- 🎨Create your own resource pack with a preset
- 📁Preset import and export
**⚙️(The current hotkey is **"B"**, but you can change it in the game settings)**
 ✨OWN CUSTOM PRESET 
## ✨ 
**Also, you can create your own resource pack with a custom Atmospherics preset!**
### 📁 How to create a preset:
```
assets\atmospherics\preset\your_preset.json
```
### 🖼️ How to add a preview:
```
assets\atmospherics\preset\your_preset.png
```
(.jpg and .jpeg formats are also supported)
> ⚠️ Important: the preview file name must exactly match the preset name!
> 
> ⚠️ The name of preset should be without a space! (🚫`Vibrant fog.json` - ✅`Vibrantfog.json`)
> 
> 📚 Your preset will automatically show up in the Preset Library within the menu.
> 
> 📢 You can also publish your RP-preset on **Modrinth** or **CurseForge**! 
> (Don’t forget to add this mod as a required dependency when uploading your RP-preset)
ㅤㅤㅤㅤ ㅤ 
 Permissions 
Modpack Permissions
ATMOSPHERICS is permitted to be included and redistributed in any Minecraft modpack, including Modrinth and Cu
```

### `texto fog`: Fog

```
Requires Fabric API (for Fabric) and M.R.U. 
# Fog
As it says on the tin - Fog is a mod that completely revamps how Minecraft handles fog, including its color, start, and end points. It creates a greater sense of depth and atmosphere in Minecraft by shifting the fog start forward, maintaining the same view distance while greatly improving the visuals of the game.
## Features
It should be noted that the majority of these features can be fully customized via the configuration screen or resource packs - if you're using Fabric, you will need Mod Menu to access the configuration screen.
### Cave Fog
As you go deeper underground, the fog gets thicker. This adds to the spooky and mysterious feel of caves, making exploration more intense and immersive. It helps create a sense of depth, making the underground environment feel more alive and engaging.
### Weather Fog Modifiers
The fog adjusts with the weather, so during rain or snow, the fog will change accordingly. This adds to the overall atmosphere, making each weather condition feel distinct and visually appealing.
### Time-based Modifiers
Fog becomes more colorful and vibrant during sunsets, sunrises. During night the fog colour will be dependent on the current moon cycle.
### Biome Fog Colors
Fog changes color based on the biome you're in, giving each area a unique look and feel. This helps create a coherent visual experience as you move through different biomes. It supports modded biomes and is easy to customize using resource packs, allowing for a highly personalized game experience.
### Sky Fixes
When flying with an elytra above the clouds, the fog gradually fades away, offering a clear view of the sky without any strange horizon lines.
Additionally, clouds maintain their natural look and are not affected by fog color, e
```

### `mr lanterns-bow`: Lanterns Belong on Walls

- Allows the placement of lanterns on walls.
- Licença: MIT. Cliente: required. Servidor: required. Downloads: 424102. Atualizado: 2026-12-14.
- Código: https://codeberg.org/ThePoultryMan/Lanterns-Belong-On-Walls
- Versões para 1.21.1 neoforge: 11. Estável mais nova: 3.6.0+1.21.1-neoforge.
  - `3.6.0+1.21.1-neoforge` (release, 2026-12-14, walllanterns-3.6.0.jar, 0.1 MB). Dependências: nenhuma declarada.
  - `3.5.1+1.21.1-neoforge` (release, 2026-11-14, walllanterns-3.5.1.jar, 0.1 MB). Dependências: nenhuma declarada.
  - `3.5.0+1.21.1-neoforge` (release, 2026-11-10, walllanterns-3.5.0.jar, 0.1 MB). Dependências: nenhuma declarada.

### `mr beltborne-lanterns`: Beltborne Lanterns

- Beltborne Lanterns — free hands, bright path
- Licença: Apache-2.0. Cliente: required. Servidor: required. Downloads: 270883. Atualizado: 2026-11-10.
- Código: https://github.com/0xCoDSnet/Beltborne-Lanterns
- Versões para 1.21.1 neoforge: 12. Estável mais nova: 1.2.7-neoforge.
  - `1.2.7-neoforge` (release, 2026-11-10, beltborne_lanterns-1.2.7-neoforge+1.21.1.jar, 0.1 MB). Dependências: required `cloth-config`.
  - `1.2.6-neoforge` (release, 2026-11-06, beltborne_lanterns-1.2.6-neoforge+1.21.1.jar, 0.1 MB). Dependências: required `cloth-config`.
  - `1.2.5-neoforge` (release, 2026-03-15, beltborne_lanterns-1.2.5-neoforge+1.21.1.jar, 0.1 MB). Dependências: required `cloth-config`.

### `texto immersive-lanterns`: Toni's Immersive Lanterns

```
Immersive Lanterns adds the ability to wear Lanterns with the Accessories mod, with dynamic lighting support and custom swinging physics!
Tired of choosing between putting a shield or a torch in your offhand? Simple, just craft a lantern and crouch-right-click to equip to your Accessories slot! The lantern will dangle from your belt and light up the area around you. When you move around in game, the lantern will swing around like a pendulum in third person.
There are a couple mods that add dynamic lighting support to lanterns in a similar way, but Immersive Lanterns is the first to feature full compatibility with Iris shaderpacks that have their own custom dynamic lighting. For example, if you equip a Soul Lantern and use Complementary, you'll get blue lighting!
Immersive Lanterns is available for 1.20.1 and 1.21.1+ on Forge and Fabric. On all platforms, it depends on Accessories and Sodium/Embeddium Dynamic Lights.
```

## Corpo e bichos

### `texto cameraoverhaul`: Camera Overhaul

```
Overly compressed outdated showcase: 
## 💡 Info???
- **Available** at Modrinth & CurseForge!
- **Supports** Fabric, Quilt, NeoForge, as well as legacy Forge!
- **Supports** Minecraft versions from `1.14` to `26.1` and newer! Make sure you get the right release!
- **Requires** Cloth Config API!
- Feels best at high framerates! Sodium, Lithium, and other optimization mods are **recommended**!
## ❗ What's this?!
**CameraOverhaul** is a highly configurable clientside Minecraft mod that attempts to improve overall satisfaction of the game through the introduction of various camera rotations, emphasizing the player's movement and improving visual feedback.
Strafing and turning around will tilt the camera sideways. Jumping, falling, and moving forward or backwards will affect the camera's pitch. Nearby explosions will shake the screen, and ceasing movement for enough time will cause the camera to gently sway around while waiting for your input.
## ⚙️ Configuration?!
You can use in-game configuration screens (Mod Menu if on Fabric/Quilt) to configure the mod in-game.
You can also manually edit the well-documented configuration file with intensity scaling for all features at 
`.minecraft/config/cameraoverhaul.toml`. 
Set any factor to `0.0` to turn its feature off. 
Negative numbers are also usually legal, allowing inverting effects, if that's your thing.
## 📖 Open Source!!!
The mod is released under the GNU General Public License 3.0. 
You're welcome to contribute over at GitHub, as 
```

### `texto first-person-model`: First-person Model

```
**First-Person Model** replaces the vanilla first person model with the third person one, immersing you into the game even further.
This mod does not change any animations, is purely visual and fully client-side, and works seamlessly on any server without requiring installation server-side.
Animations that fit the perspective granted by this mod are provided by the dependency mod, Not Enough Animations.
Open your eyes and see what you would actually see.
### Revamped First Person
- Uses the third person model for the first person perspective
- See your body when you look down
- See all third person animations
### Configurability
- Toggle between vanilla first person and this implementation using F6
- Vanilla Hands toggles between vanilla and this implemenation depending on your view angle or what you are holding
| Minecraft | Loader | Status | Version | Note |
| ------------ | ---------------------- | --------------- | -------- | ---------------------------------------------------- |
| 1.16.5+ | Fabric/Forge*/NeoForge | ✅ Supported | Latest | |
| *1.16.5 | Forge | ⚠️ Unsupported | Outdated | Unsupported, until it gets support for JarInJar mods |
Mods that change the player model in a non-vanilla friendly way may be incompatible due to the need to disable rendering of the player head. If you see the inside of your head, you are likely running an incompatible mod.
### Does this n
```

### `texto munch`: Munch

```
# Munch
**Eat it, and watch it disappear.**
Munch adds eating and drinking animations to Minecraft. Every time you chew, a bite comes out of your food. When you drink, the potion, milk or honey drains out until only the bottle or bucket is left.
No hand-drawn frames: Munch works from the item's own texture. That means **every food and drink in the game animates, modded ones included**.
## Features
### Bites
### Draining
### Modded food
Munch reads each item's texture, so food from other mods works without any setup.
### Everyone eats
* Works in first person, third person, for other players, and for mobs that eat or drink from their hand (like a witch drinking a potion).
* Works with the main hand and the off hand.
* Other players only see your bites if they have Munch installed too.
## Settings
Open the settings from **Mod Menu** (Fabric) or the **Mods** list (NeoForge / Forge).
| Setting | What it does | Default |
| ------------------------ | ------------------------------------------------- | ------- |
| Munch | Turn every animation on or off | On |
| Bites | Food loses a bite with every chew | On |
| Draining | Potions, milk, honey and stews empty as you drink | On |
| Other Players &amp; Mobs | Show animations on others, not just you | On |
Settings are saved in `config/munch.json`.
## Supported versions
| Loader | Minecraft |
| -------- | -------------------------------- |
```

### `texto fresh-animations`: Fresh Animations

```
```Early access versions are available on Ko-fi and Patreon with a Golem Tier Membership``` 
---
# 
Fresh Animations is a work in progress resource pack that gives an animation overhaul to the creatures in the default look of Minecraft. The aim is to make the mobs more dynamic and believable. 
 show animated mobs list 
```
Version 1.0:
Villager, Iron Golem, Witch, Vindicator, Evoker, Pillager, Ravager
Version 1.1:
Creeper, Zombie, Husk, Zombie Villager, Skeleton, Wither Skeleton, Illusioner
Version 1.2:
Pig, Wandering Trader, Phantom, Blaze
Version 1.3:
Enderman, Guardian, Elder Guardian, Spider, Cave Spider, Silverfish, Vex
Version 1.4:
Drowned, Stray
Version 1.5:
Sheep, Cow, Mooshroom, Chicken, Dolphin, Turtle, Llama, Trader Llama, Fox, Giant
Version 1.6:
Horse, Skeleton Horse, Zombie Horse, Donkey, Mule, Wolf, Ocelot, Cat, Parrot
Version 1.7:
Piglin, Piglin Brute, Zombified Piglin, Hoglin, Zoglin, Ghast, Strider, Magma Cube
Version 1.8:
Axolotl, Slime, Frog, Tadpole, Cod, Salmon, Tropical Fish, Pufferfish
Version 1.9:
Endermite, Shulker, Goat, Allay, Bee, Sniffer
Version 1.9.1:
Bogged
Version 1.10:
Bat, Snow Golem, Squid, Glow Squid, Happy Ghast
Version 1.11:
Polar Bear, Panda
More to come!
Rabbit, Armadillo, Camel, Camel Husk, Sulphur Cube, Breeze, Nautilus, Zombie Nautilus, Copper Golem, Creaking, Warden, Wither, Ender Dragon
```
---
## Requirements
This resource pack is made possible with an OptiFine feature called custom entity models (CEM) to add new entity models and animations. 
**Entity Model Features and Entity Texture Features (EMF & ETF) is recommended as an alternative to OptiFine.**
---
## Extension Packs
Fresh Animations Extensions are extra resource packs with additional features for Fresh Animations.
- Load these packs above Fresh Animations to work correctly.
- These packs are mostly suited for the vanilla look and aren't friendly to other resource packs.
- Most are made for and require Fresh Animations.
### All Extensions ↗ go to project page
- 
```

### `mr hudless`: Hudless

- Automatically hides HUD elements with customizable conditions and smooth animation.
- Licença: CC-BY-ND-4.0. Cliente: required. Servidor: unsupported. Downloads: 10845. Atualizado: 2026-07-22.
- Código: https://github.com/ZipeStudio/hudless
- Versões para 1.21.1 neoforge: 2. Estável mais nova: 2.0.6+1.21.1+neoforge.
  - `2.0.6+1.21.1+neoforge` (release, 2026-07-22, Hudless-2.0.6+1.21.1+neoforge.jar, 0.2 MB). Dependências: optional `yacl`.
  - `2.0.5+1.21.1+neoforge` (release, 2026-05-07, Hudless-2.0.5+1.21.1+neoforge.jar, 0.2 MB). Dependências: optional `yacl`.

### `mr auto-hide-hud`: Auto Hide HUD

- A simple yet highly configurable mod that auto hides the HUD after a period of inactivity
- Licença: LicenseRef-All-Rights-Reserved. Cliente: required. Servidor: unsupported. Downloads: 3924. Atualizado: 2026-12-20.
- Código: não informado
- Versões para 1.21.1 neoforge: 6. Estável mais nova: 1.21.1-1.3.2.
  - `1.21.1-1.3.2` (release, 2026-09-25, autohidehud-1.21.1-1.3.2.jar, 0.5 MB). Dependências: nenhuma declarada.
  - `1.21.1-1.3.1` (release, 2026-09-21, autohidehud-1.21.1-1.3.1.jar, 0.5 MB). Dependências: nenhuma declarada.
  - `1.21.1-1.3` (release, 2026-08-16, autohidehud-1.21.1-1.3.jar, 0.5 MB). Dependências: nenhuma declarada.

## Mundo

### `texto immersive-seasons`: Immersive Seasons

```
Immersive Seasons 
Immersive Seasons (formerly Immersive Snow Reloaded) is a lightweight mod that adds global snow coverage. Unlike other similar mods, Immersive Seasons uses a **completely dynamic** snow coverage system, resulting in a **gradual transition**. Immersive Seasons is a fork of [Immersive Snow][4]. Intended for use with a season mod.
Features:
- **Snow recalculation** upon chunk loading. No more winter chunks in the summer!
- **Dynamic snow coverage** based on weather. No harsh transitions!
- **Leaf litter removal** in the winter. No more out-of-place leaf litter in the winter!
- **Biome and block blacklists**. Configure it to your liking!
- **Live updates** for chunks that are not simulated. Seamless connectivity!
### Compatibility
The mod is not intended for use on its own. Whilst it will run by itself, it won't do much. The following mods are supported for integrations:
- **Season Mods:** Snow coverage adapts based on the current season.
 - [Serene Seasons (Fabric/Forge/NeoForge)][1]
- Snow recalculation is also compatible with [Snow! Real Magic! (Fabric/Forge/NeoForge)][2], in that blocks like grass, flowers, fences, walls, etc. will be replaced with their snowy variant.
- Leaf litter removal is compatible with [Vanilla Backport (Fabric/Forge/NeoForge)][5], [Perfect Parity: Spring To Life Edition (Fabric)][6] and any other mod that adds leaf litter in the Minecraft namespace.
- [Create: Steam 'n' Rails][7]: Check out [Immersive Seasons: Create Compat][8]!
 Commands 
Immersive Seasons includes the following commands:
- `/is recalculate`: Adds the chunk you're standing in to the queue.
- `/is recalculate all`: Adds all loaded chunks from the current dimension into the queue.
- `/is forget`: Clears the queue.
- `/is heightmaps`: Gives you information about the heightmap of the column you're standing in.
- `/is reload`: Reloads the config.
 Configuration 
The config file in Immersive Seasons 3+ should have the following options:
- `minChunksToProcessPerTick`: The minimum amount of chunks to process per tick.
- `maxChunksToProcessPerTck`: The maximum amount of chunks to process per tick.
- `maxUnsimulatedChunksToUpdatePerTick`: The maximum amount of 
```

### `texto snow-real-magic`: Snow! Real Magic! ⛄

```
# Snow! Real Magic! ⛄
A simple tweak mod that enriches the vanilla snow layer's behavior.
## Features
With this mod you can:
- Place snow and a fence/wall/tall grass in the same block!
- Enjoy snow-covered slabs, stairs, walls, fences and fence gates — they can also generate naturally in the world!
- Watch snow layers fall like sand. Falling snow that touches a water source turns into ice
- See snow layers pile up during a snowstorm (thunder) — or during any snowfall
- Walk on snow layers with a thinner collision box, just like in Bedrock Edition
- Land softly on snow: the more layers, the less fall damage
- Place blocks into snow directly — snow is always replaceable as long as it is not a full layer
- Right-click snow with a shovel, or sneak + right-click with an empty hand, to scrape off a snowball (consumes one layer)
- Right-click a snow-covered block with both hands empty to toggle its fancy snow overlay
- Make snow never melt, make it melt in warm biomes, or let it melt away naturally over time
- And more!
All features can be toggled in the config.
 Joke feature 
Two game rules, `snowrealmagic:blizzardStrength` (1–8, max layers) and `snowrealmagic:blizzardFrequency` (N/10000 per tick per chunk), make snow blocks fall from the sky. Have fun!
## Customization
 Tweaking behavior with block tags 
Datapacks can change which blocks interact with snow by adding to the mod's block tags. To append entries, create the file under the `snowrealmagic` namespace in your datapack, e.g. `data/snowrealmagic/tags/block/containables.json`:
(Also see Editing tags using KubeJS)
```json
{
 "values": [
 "mymod:my_flower",
 {
 "id": "#mymod:my_pebbles",
 "required": false
 }
 ]
}
```
Available tags:
- **containables**: Blocks that snow can be placed into, turning them snow-covered. (Default: `plants`, `offset_y`, `expand_model` and `#c:chains`)
- **not_containables**: Blacklist. Blocks here can never contain snow, even if they are in `containables`. (Default: `#minecraft:leaves`)
- **plants**: Plants that become snowy plants when snow covers them. Compared to #containables, it will be able to be detected by shaderpacks to make them swing, but as far as I know, no shaderpacks sup
```

### `texto snow-under-trees`: Snow Under Trees

```
This mod was made during the MMD WinterJam 2019!
### Functionality
Snow Under Trees adds, who would have thought, snow under trees. This will happen whenever new chunks are generated, or when it is snowing. Do note, that only biomes in which it is cold enough to snow are affected. Normal forests for instance will be unaffected. 
# Mod Support
- Modded biomes
 - Terralith
 - Oh The Biomes You'll Go
 - Oh The Biomes We've Gone
 - Biomes O' Plenty
 - ...
- Snow! Real Magic!
- Serene Seasons
- Eternal Winter
- Dynamic Trees
- Moonrise
If you want to see other mods supported or any listed support here does not work, feel free to open an issue on GitHub.
### Showcase
Here you can see a comparison between the same vanilla Snowy Taiga biome generated without (before) and with (after) this mod installed:
### Config
- *enable_biome_feature* - Setting this to false will disable snow from generating
```

## Shader

### `texto complementary-reimagined`: Complementary Shaders - Reimagined

```
### About
Complementary Shaders is a shader pack for Minecraft Java Edition with exceptional attention to detail, high standards of quality, and top tier optimisation. It offers a ton of high quality effects, two default visual style choices, custom effects for almost every block in the game, profiles ranging from Potato to Ultra and it's designed to never be obstructive during gameplay. It started as an edit of BSL Shaders in 2018, and it received countless major updates including a complete rewrite to meet the standards of our community. Complementary Shaders is dedicated to be shaped by user feedback over anything else, and it still receives regular updates to this day.
"Reimagined" is one of the two default styles Complementary Shaders r5 comes with. It focuses on preserving the unique visual elements of Minecraft and providing a reworked vanilla feel. **Learn more about the two styles here.**
### Choose Your Style
Complementary Shaders comes with two distinct visual style options. The only difference between these two styles is the default settings. The Unbound style is designed for people looking for a more realistic experience, while the Reimagined style is made to reimagine Minecraft while preserving its unique visual elements. Please note that you can still customize everything after you download either style. You can switch to blocky clouds on the Unbound style, or use realistic water on the Reimagined style. All settings are located in Shader Options.
-------------------- **Unbound Style** ---------------------------------------- **Reimagined Style** --------------------
### Installation
**New:** You can just download the **Complementary Installer** and click Install to automatically do all the steps below.
**-** First you need to install the **Iris** mod to be able to load shaderpacks.
**-** Then you need to launch the game, and get to the Shaderpacks/Shaders menu in Video Settings.
**-** Open the shaderpacks folder by clicking the button in the menu.
**-** Download Complementary Shaders and put it in the shaderpacks folder. (Please don't unzip the file)
**-** Get back in the game, and choose Complementary in the shaderpacks menu. (Refresh the menu if it doesn't appear)
### Other
**-** Check out the **Complementary Development Website** for more information.
**-** Join the **Complementary Discord** community if you have any questions, or just want to talk.
**-** If you would like to support the development of Complementary, you can do so on **Patreon**.
```

### `texto iris`: Iris Shaders

```
## Links
* **Visit our website for downloads and pretty screenshots!**
* **Visit the shaders section to find shader packs!**
* Visit our Discord server to chat about the mod and get support! It's also a great place to get development updates right as they're happening.
* Visit the developer documentation for information on developing, building, and contributing to Iris!
## Installation
You can find a guide to installation here.
## FAQ
- Find answers to frequently asked questions on our FAQ page.
- Iris supports almost all shaderpacks, but a list of unsupported shaderpacks is available here.
- A list of unfixable limitations in Iris is available here.
## More Info
More info can be found on our README.
```

