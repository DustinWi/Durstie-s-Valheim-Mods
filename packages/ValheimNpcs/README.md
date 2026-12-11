# Valheim NPCs (server-side) — v0.17.12 (farmer shop job)

Built and verified against Valheim 1.0.21 (server) and 1.0.30 (client) assemblies.

Dedicated-server BepInEx plugin. Vanilla clients need nothing installed.

## Commands (normal chat or shout, **no leading slash**)

Since v0.9 the recruit comes first: **`npc <name|all> <action> [options]`**, e.g. `npc Sigrid hunt boar`, `npc all follow`, `npc Bjorn gather flint`. Leave the name out to talk to every recruit within 60 m (`npc follow`). The old order (`npc follow Sigrid`) still works, and is the only one `fields` accepts (`npc fields Astrid`). Recruits can't be named after a command word.

| Command | What it does |
|---|---|
| `recruit` | Take in the nearest creature that surrendered (within 10 m). It starts following you. |
| `npc [name\|all] follow` | Your recruits within 60 m (or the named one, or all) follow you. |
| `npc [name\|all] stop` | Your recruits within 60 m (or the named one, or all) hold position (they walk back to the spot after a fight). |
| `npc [name\|all] gather [resource, ...]` | Gather around here: berries, mushrooms, flint, stone, branches, honey from beehives... and stackable items on the ground. With resources, only those: a comma list of item names and/or Store group words (e.g. `npc gather raspberries`, `npc Sigrid gather blueberries, raspberries, mushrooms`, `npc Sigrid gather cooking`). |
| `npc [name\|all] hunt [animal]` | Hunt around where you stand (80 m): any game (boar, deer, hare...) or the named animal (`npc Sigrid hunt boar`, `npc hunt neck`). The catch goes into a chest. Never tamed animals or ones being tamed. |
| `npc [name\|all] adventure [on\|off]` | Adventure mode (v0.13). When its gathering/hunting spot runs out, the recruit goes out on its own (up to 600 m) to find more and brings it home. No on/off = show the setting and trip status. |
| `npc [name\|all] drop` | Drop what the recruit carries (hands and hunting pouch) at its feet. |
| `npc [name\|all] don` | Walk to its gear locker and take the best tool. |
| `npc [name\|all] doff` | Walk to its gear locker and put its tool back. |
| `npc [name\|all] repair` | Take its damaged tool and locker gear to your nearest repair shop (200 m) and collect anything of its that's ready, even if the repairman isn't working. |
| `npc [name\|all] work` | Work at its shop: the building with a sign `Shop: <name>` (cook at a snack bar, repairman at a forge, maintenance worker at a shack, farmer at a farm). `npc follow`/`npc stop` ends the shift. |
| `npc <name> home` | The recruit's home (sign `Home: <name>`): where each dial sign is and which are missing. |
| `npc fields [name\|all]` | A farmer's fields: spots growing, ripe, empty and to clear, and what each still needs. The name goes after `fields` (`npc Astrid fields` is refused). |
| `npc [name] paths [redo\|show\|hide]` | A maintenance worker's path network (links, progress); `redo` grades it all again; `show` / `hide` put up and take down signs marking the plan. |
| `npc [name\|all] protect` | Combat order (default): defend you, and itself. |
| `npc [name\|all] fight` | Combat order: attack any wild monster within 20 m. |
| `npc [name\|all] flee` | Combat order: run away from danger. |
| `npc [name\|all] hide` | Combat order: run to the nearest base when in danger (flee if there's none within 150 m). |
| `npc <name\|all>` | What that recruit is doing (same line as `npc list`). Also `npc <name> status`. |
| `npc list` | List your recruits, their behavior and distance. |
| `npc map [on\|off]` | Show or hide your recruits on the map (player-style icon with their name, updates every 2 s). On by default. |
| `npc chests` | Chests within 40 m with a `Store:`, `Recruit:`, `Repairs` or `Pickup` sign: what each takes and how full it is. |
| `npc [name] dismiss` | Release your nearest (or the named) recruit back to normal AI. It may attack you. |
| `npc [name] name <new>` | Rename your nearest (or the named) recruit. One word, up to 16 characters (letters, digits, `'` or `-`). |
| `npc [name] give <player>` | Hand your nearest (or the named) recruit to another online player. Their capacity applies. |
| `npc signs [remove\|redo\|flip]` | (admin) Automatic chest signs within 200 m: remove them (they don't come back on those chests), redo them, or flip which side of a chest is the front and redo. |
| `npc listall` | (admin) Every recruit in the world, its owner and whether the owner is online. |
| `npc release <player>` | (admin) Dismiss all recruits of a character, online or offline. |
| `npc fakeowner` | (admin, testing) Give your nearest recruit to an always-offline fake player "TestViking", or take it back. |
| `npc ripen <crop\|all>` | (admin, testing) Everything growing in every working field within 100 m is ripe right away. |
| `npc spawn <Prefab> [count] [level]` | (admin, debug) Spawn creatures 5 m in front of you, e.g. `npc spawn Troll 1 3` (level 3 = 2 stars). Vanilla `spawn` only works for the host, so it can't be used on a dedicated server. |
| `npc forcerecruit` | (admin, debug) Instantly recruit the nearest eligible creature, ignoring surrender and the limit. |
| `npc help` | Show commands. |

Speech bubbles stay where the recruit was when it spoke: vanilla clients only attach bubbles to players, and re-sending to move one would repeat the line in chat.

Replies appear as a top-left HUD message, and each recruit that heard the command answers with a speech bubble above its head (e.g. "On my way!", "Holding here."). Recruits out of range stay silent, so you can tell who's listening. `npc list` makes nearby recruits call out "Here!". Lines per behavior: `NpcSpeech.RegisterLines("<behavior id>", ...)`; range and on/off under `[Speech]` in config. Other players also see the chat line.

The in-game player list (Esc menu) shows an extra entry, **"NPCs (type npc help)"**. That's the chat relay: on Steam, the vanilla client sends each chat line to every player in the list, and a dedicated server isn't a player, so without it the server never sees chat (and a solo player's chat never leaves their PC). Clients send chat to that entry, which is the server. Name and on/off in config (`[Commands] ChatRelayName / ChatRelayEnabled`).

## Combat and job orders (v0.5)

Each recruit has a **job** (`follow`, `stop`, `gather`) and, separately, a **combat order** (`protect`, `fight`, `flee`, `hide`). Changing one keeps the other. `npc list` shows both, e.g. `Bjorn (Greydwarf) [1] - gather raspberries, protect - 12m - HP 40/40 - carrying 23/50 Raspberries`. While it deals with danger, its job pauses; afterwards a follower catches up and a stop/gather recruit walks back to its spot.

**Combat orders**
- **Protect** (default for new and existing recruits): attacks monsters within 15 m of you that are hunting someone, and anything that hits the recruit. When you're far away (e.g. it's gathering), it only defends itself.
- **Fight**: attacks any wild monster within 20 m of itself.
- Both give up a chase when the target is 30 m from where the recruit belongs (next to you when following, else its post). Never players, tamed animals, other recruits or passive animals (deer etc.). Recruit hits never damage player buildings.
- **Flee**: when a monster hunting someone comes within 15 m (or something hits it), it runs away, then goes back to its job after 5 s of calm.
- **Hide**: runs to the nearest base within 150 m and waits there until 10 s of calm. "Base" is the vanilla PlayerBase area, where monsters don't spawn: workbench, campfire, hearth, torches, beds, portals and other crafting stations. No base in range: it flees instead.
- Fighting uses the creature's own vanilla AI and attacks, aimed at the target the mod picks. If the server's animations don't trigger hits (headless server), the mod lands the hit itself `AttackHitDelay` (0.5 s) after the attack starts; clients still see the vanilla attack animation.

**Gather**
- Collects within 30 m of where you gave the order: pickables (berries, mushrooms, flint, stones, branches, thistle, crops...) and stackable items lying on the ground (never gear). Respects wards: nothing inside someone else's active ward unless you're permitted.
- One carry slot: one item type, up to a full stack (e.g. 50 raspberries).
- Full stack (or nothing more of that item around): it walks to the nearest chest within 20 m of itself or its gathering spot that has room, and puts it in. Chests: any chest a player built (not carts, ships, gravestones or world loot chests in huts and dungeons, v0.5.10), not open by someone, not someone else's private chest, not behind someone else's ward.
- Full with no chest nearby: it takes the stack to the nearest base within 150 m. No base either (v0.5.5): it complains ("I'm carrying so much and there's nowhere to put it!") and follows you, still carrying the stack, and keeps moaning about it every ~30 s (`[Gather] ComplainSeconds`, randomized) with a rotating set of lines until you `npc drop` or it gets to a chest (v0.5.6).
- Nothing left to gather (v0.5.3): it stores what it carries in a chest near its spot if there is one, then walks to the nearest base within 150 m (`[Gather] BaseRange`), stores the rest in a chest there, and waits there (`npc list` shows `wait at base`): it meanders within ~8 m, and if it still carries something (no chest at base) it complains every ~30 s and checks for a chest every 5 s; build one and it walks over and stores the stack (v0.5.7). Every 30 s (`[Gather] ResumeCheckSeconds`) it checks its old gathering spot; when more of its resource is there (bushes regrew, new drops) it says so and goes back to gathering there (v0.5.8). `npc follow`/`stop`/`gather` give it a new job. You get a HUD message ("Sven ran out of Raspberries to gather and is waiting at base."). No base in range (v0.5.4): it goes back to following you, keeping what it carries.
- It drops what it carries when dismissed or killed, or on `npc drop`. The carry slot is saved in the world.
- Needs its body, i.e. a player within 100 m, and its owner online.
- Unknown resource names are refused (`npc gather banana`). Names match English item names or prefab names, singular or plural.
- Lists and groups (v0.12): `npc Sigrid gather blueberries, raspberries and mushrooms` (commas, `and`, `;`, `/`, `+`; plain spaces work too when every word is known). Each word is first tried as a Store group word (meat, berries, mushrooms, ore, wood, stone, leather, trophies, food, cooking), then as an item name, exactly like `Store:` signs. A list or a group word also fills the pouch ([Hunt] PouchSlots, 3), so several kinds go to the chest in one trip; a single item keeps the one-slot behavior. Tool-tier rules still apply per tree/rock for chop/mine items in a list.
- `cooking` group (v0.12): every raw cooking ingredient, read from the game: cooking-station inputs plus the ingredients of the cauldron/oven food recipes, minus crafted items (dough, sausages...). Works on Store signs too (`Store: Cooking`).

**Base healing (v0.5.1-0.5.2)**: a recruit inside a base area (vanilla PlayerBase: workbench, campfire, hearth, bonfire, torches, beds, portals, forge...) with no hostile creature within 20 m (`NoEnemiesWithin`) heals 2% of its max health per second on top of vanilla regeneration (a 100 HP recruit is full in under a minute). It pauses for 5 s after the recruit is hit. Config `[Healing] BasePercentPerSecond` (0 = off), `NotHurtForSeconds`.

**Fire safety (v0.5.11)**: when picking a base (Hide, gatherers returning), recruits prefer a piece that doesn't burn (workbench, bed, chest area) over a campfire or torch, stand next to it outside any flames, and never wander into fire while waiting at base.

Config: `[Combat]` DefaultOrder, ProtectRange, FightRange, Leash, FleeRange, FleeCalmSeconds, HideRange, HideCalmSeconds, AttackHitDelay; `[Gather]` Radius, ChestRange, BaseChestRange, ComplainSeconds.

Code: `Combat/` (orders, controller, base finder), `Jobs/` (carry slot, gathering and chests on ZDOs), `World/` (prefab facts, ZDO area scans, ward checks), `Behaviors/GatherBehavior.cs`, combat hooks in `Sim/Bodies.cs`.

## Tools and gear lockers (v0.6)

- **Gear locker**: put a sign reading `Recruit: <name>` within 3 m of a chest you built. That chest is the recruit's locker. Gathering never stores resources there.
- One tool slot: anything with chop or pickaxe damage (axes, pickaxes, battleaxes). `npc don` takes the best tool from the locker, `npc doff` puts it back. The tool is saved in the world, shown in `npc list`, dropped on death/dismiss.
- `npc gather <resource>` chops or mines when the resource comes from trees/logs/stumps or rocks/deposits (e.g. `wood`, `fine wood`, `core wood`, `stone`, `copper`, `tin`). It fetches a suitable tool from its locker first. Plain `npc gather` never chops or mines.
- Vanilla rules: tool tier vs. the object's minimum tier, damage modifiers, durability wear per swing. A broken tool goes to the repair shop if its repairman is working (v0.10), otherwise back to the locker, and another is taken if available.
- Hits are sent through the vanilla damage RPC to the object's owner, so trees fall and drops spawn as for a player. Config: `[Tools]` DamageMultiplier, DurabilityMultiplier, SwingSeconds, TargetTimeout, LockerRange, SignRange.
- Limits: vanilla clients don't show the tool in the creature's hands; renaming a recruit unlinks its locker until the sign is changed.

## Blueprints and building (v0.7)

- **Save:** put a sign `Blueprint: <name>` next to your building and a standing torch within 3 m of the sign. Light the torch (add resin): the server saves the piece nearest the sign plus every piece touching it (chained), tells you, and puts the torch out again. Light it again to re-save. `npc blueprint save <name>` does the same (no sign nearby: saved around you, facing your way).
- Blueprints are files in `BepInEx/config/ValheimNpcs/blueprints/`, shared by all players. Only the player who saved one (or an admin) can overwrite or delete it. `npc blueprints` lists them, `npc blueprint delete <name>` removes one.
- **Build:** place a sign `Build: <name>` where it should go. The building ends up relative to that sign the way it was relative to the Blueprint sign, so turning the sign turns the building. `npc build [recruit|all] [name]`.
- The recruit first shapes the ground under the building to match the original site (hoe level-ground, at most `[Build] MaxLevelChange` 4 m), then places pieces bottom-up at `[Build] PiecesPerMinute` (10). Posts that still don't reach the ground get copies stacked under them. Free for now (no materials). Pieces count as built by the recruit's owner.

## Recruits on the map (v0.9.6)

Each recruit is sent to your game as an extra entry in the player list with a public position, so the vanilla map shows it like a player: icon plus name, moving every 2 s. By default you only see your own recruits ([Map] OnlyOwnRecruits; false = everyone's, labelled "Sigrid (Durstie)"). Side effect: they also show in the Esc player list. `npc map off` hides yours (until restart); [Map] ShowRecruits = false turns it off for everyone.

## Hunting (v0.9)

- `npc [name|all] hunt [animal]` hunts within [Hunt] Radius (80 m) of where YOU stand when giving the order (v0.9.5). No animal = any game: the animal faction (deer, hare...) plus [Hunt] GameAnimals (Boar, Deer, Hare, Chicken, Hen). A named animal can be any wild non-boss creature (`npc hunt neck`).
- **Never** hunts tamed animals, or animals someone has started taming (fed them). Animals inside someone else's ward are left alone.
- Killing is vanilla: the recruit's own attacks, like the Fight order. It gives up on an animal after [Hunt] ChaseSeconds (30) or if it runs well past the area, and leaves it alone for a minute. Combat orders still apply to monsters (and to an animal fighting back).
- After a kill it waits [Hunt] LootSeconds (2.5) for the drops to land, then picks up everything around the body into its hands plus a **pouch** of [Hunt] PouchSlots (3) extra slots, since one boar drops meat, leather and a trophy. `npc list` shows the pouch.
- A full stack or no free slot: it takes the catch to a chest (same rules as gathering, `Store:` chests first), or makes a trip to base and comes back.
- Before looking for live game, it picks up drops of the animals it hunts (e.g. raw meat, leather scraps, boar trophy for `hunt boar`) already lying anywhere in the hunting ground, outside water and others' wards (v0.9.9).
- No game for [Hunt] IdleSeconds (60): it stores its catch and waits at base. Every 30 s it checks its hunting spot and goes back when game shows up. Animals only spawn near players, so it may wait until someone goes past.

## Adventure mode (v0.13)
- Off by default, per recruit: `npc Sigrid adventure on`. Server switch: [Adventure] Enabled.
- Starts from **wait at base**: a gatherer or hunter that ran out at its spot (and carries nothing) looks for the nearest patch with roughly [Adventure] MinYield (10) items of what it was ordered to collect, within [Adventure] MaxRange (600 m) of its spot. With a player around it skips its own spot (the normal job handles that); with nobody around its own spot counts too.
- Near a player it walks for real. Beyond body range it is **simulated**: its saved position moves at walking speed (its map icon moves, labeled "(adventuring)"), it works through the patch, and comes back the same way.
- Only real things on already-explored land, used up like a player would: bushes are marked picked (they regrow), trees and rocks are removed (no stumps or logs left), animals are removed. Never tamed or being-tamed animals, nothing in someone else's ward, nothing within [Adventure] AvoidBuildings (25 m) of anything a player built, no beehives, nothing near a player.
- Tool rules as at home: tier checks, wear per simulated swing (a tool that breaks ends the trip with nothing from that tree/rock). Drops it wasn't asked for, and drops beyond hands + pouch, are left behind.
- Safety: never into a biome harder than its own home biome (+[Adventure] HarderBiomes), never across deep water. [Adventure] InjuryChance (0.15 per trip; half in easier biomes) brings it back hurt; DeathChance is 0 by default. Below RestHealth (60%) it rests at base and heals before going again.
- Back home it unloads like usual (Store chests first, then a chest within 50 m of the base spot), tells you what it brought, and sets out again. Nothing worth the trip: it tells you why and looks again every [Adventure] RetryMinutes (10).
- Any new order ends the trip: it walks home first, then obeys (`npc X follow` comes straight to you). A gather/stop order given while it's far away is moved back home. Trips pause while you're offline. `npc X adventure off` lets the current trip finish.

## Recruit homes (v0.14)

- A sign `Home: <name>` on a building (plain `Home` claims your nearest recruit) makes it that recruit's home: a place to change its settings without typing.
- Blank signs touching the building become dials, nearest the Home sign first: Status, Job, Combat, Adventure, Category, Apply. Writing one of those words (or `Target` for Category) on a sign gives it that role; the sign that had it becomes a plain sign for good (until a dial name is written on it). Signs on chests are never dials.
- Hit a dial (fists or anything) to move it to the next value: Job follow/stop/gather/hunt/work (work only with a Shop sign), Combat protect/fight/flee/hide, Adventure on/off, Category = Store group words while gathering, `[Hunt] GameAnimals` while hunting. Status: hit for the status line.
- With an Apply sign, hits only stage changes; Apply carries them out like the chat commands and counts down `[Homes] ApplySeconds` (30) before the dials revert. Without one, each hit applies at once.
- Dials refresh every `[Homes] RefreshSeconds` (2) from the recruit, so chat orders show. Server-owned and unbreakable while the Home sign stands; owner only.

## Chest signs and Store chests (v0.9)

- **Automatic signs:** every player-built chest near a player gets a blank vanilla sign on its front, once. Chests that already have a sign attached are skipped. Automatic signs are **indestructible** (v0.9.3): weapons and the hammer can't damage or remove them, but you can edit the text; the sign simply disappears (no wood) when its chest is destroyed. Admins can still `npc signs remove`. Turn off with [Chests] AutoSigns = false; admins can `npc signs remove|redo|flip`. If signs end up on the back of chests, `npc signs flip` once fixes it ([Chests] FrontYaw).
- Only a sign **attached** to a chest (touching it) belongs to it; if a sign touches two chests, the nearer one. This also applies to `Recruit:` locker signs now (v0.9.2), so a locker sign standing next to a chest no longer counts.
- **`Store: <items>`** on a chest's sign, e.g. `Store: Blueberries`, `Store: Raw meat, Deer meat`, `Store: Meat`. Item names in English or prefab names, plurals fine. Group words: meat, berries, mushrooms, ore, wood, stone, leather, trophies, food (cooked), cooking (raw ingredients, v0.12). The same words work in `npc gather`.
- A Store chest only ever gets its items from recruits. A recruit carrying a matching item uses a Store chest for it anywhere within [Chests] StoreRange (150 m) before any closer ordinary chest. If the Store chest is full it says so and uses another chest.
- A Store chest inside a **shop** is the one shop chest gatherers and hunters fill, so `Store: Raw meat` in the cook's stall makes hunters supply the cook. The cook puts its food in a matching Store chest in the shop first (e.g. `Store: Food`), else the chest nearest its stand, never in a Store chest for other items.
- Editing an automatic sign to `Recruit: <name>` turns that chest into the recruit's gear locker.

## Shops and jobs (v0.8)

- Any building becomes a recruit's workplace with a sign **Shop: &lt;name&gt;** on it (optionally a job: **Shop: Leif - cook**). The shop is the sign plus every player-built piece touching it, plus chests, stations and fires set right next to it.
- The worker stands on a rug in the shop if there is one, otherwise about 1m behind the sign (the building side), facing out. `npc work [name|all]` sends them; `npc follow` / `npc stop` ends the shift. The job survives restarts. Combat orders still apply; afterwards they walk back.
- The job is picked from the shop's stations unless the sign names one. Jobs are pluggable (`Shops/IShopJob`); the first is **cook**.
- **Cook:** puts raw food on cooking stations/ovens (really, players see it) and takes it off before it burns; makes cauldron recipes allowed by the cauldron's level ([Shops] CraftSeconds each); feeds the fires/oven from fuel in the chests. Ingredients from any shop chest, food into the chest nearest the stand spot. Best food first, up to [Shops] StockLimit of each. Since v0.16 a cook that has made a food (remembered per cook, survives restarts) never spends that recipe's ingredients on a lesser food (e.g. after boar jerky, boar meat waits for honey instead of going on the spit).
- Shop chests are off-limits to gatherers (except a `Store:` chest for what they carry, v0.9). A "Recruit: &lt;name&gt;" gear locker next to the shop stays a locker.

## Repairman and repair trips (v0.10)

- **Repair shop:** a `Shop: <name>` building with a workbench, forge, black forge or galdr table makes its worker a **repairman** (a kitchen in the same building makes it a cook unless the sign says `- repair`). Give it a chest with a sign `Repairs` (drop-off; any text starting with "Repair" or "Drop off") and one with `Pickup` (finished items; also "Pick up", "Repaired", "Done", "Ready"). One chest = both.
- Vanilla repair rule (InventoryGui.CanRepair): the item's recipe repair/crafting station must be in the shop, at level (station + extensions in range, capped at 4) >= the recipe's minimum station level. Free. [Repair] Seconds (5) per item at the station, broken items first, then the most worn. Finished items go to Pickup. Unfixable ones go there too, with the reason told to the owner (re-checked after 60 s). Players can use it for their own gear. If the Pickup chest is open, the repairman waits until it's closed.
- **Safe chest writes (v0.14.5, World/ChestGuard.cs):** before any recruit puts items in or takes them out of a chest, the server takes the chest over and waits 1.5 s, writes, then holds it 2.5 s more so clients load the new contents. A player who presses E in that window gets the chest opened right after. This stops a player's stale open copy from wiping what a recruit put in.
- **Gatherers:** they use their owner's nearest repair shop within [Repair] ShopRange (200 m) whose worker is one of the owner's recruits. A tool that breaks while the repairman is on shift: to the locker (spare tool, plus locker gear below [Repair] WornPercent 25%), drop everything at Repairs, back to work. No spare: wait at the shop up to [Repair] WaitMinutes (10) and take the tool back. Repairman off shift: old behavior (locker swap).
- On base trips a gatherer also drops off a tool below 25% (shop open) and collects its ready gear, which goes into its locker (or its hands if empty). Items at the shop carry the recruit's name in item custom data (`npcmod_repair_for`/`_owner`), removed on pickup. What it carries for repair survives restarts (`npcmod_repairbag`) and drops on death/dismiss. `npc <name>` shows it. [Repair] MaxItems (6) per trip.
- Not enforced: the station's roof rule.

## Maintenance worker (v0.11)

- **Shack:** a `Shop: <name> - maintenance` sign (also "handyman", "caretaker", "janitor", "upkeep"...), or a plain `Shop: <name>` on a building with a **Hammer on an item stand or armor stand** (in or right beside it). `npc <name> work`. Unlike other workers it leaves its building; it idles at the shack.
- **Repairs:** your pieces (creator = you; your recruits build as you) within [Maintenance] Radius (80 m) of the shack below RepairBelowPercent (90%), nearest to him first, RepairSeconds (3) each, on the timer (walking is for show). No workbench/forge needed (v0.12.1); [Maintenance] NeedsStation = true restores vanilla's station-in-range rule. Free. Done via vanilla RPC_Repair on the piece's owner. Repairs always come before path work.
- **Second round + reviews (v0.15.2):** after a path's grading passes, it is re-routed (profile rebuilt from the graded ground) and graded once more before painting ([Maintenance] SecondRound). Every [Maintenance] ReviewMinutes (20) of down time, the finished path reviewed longest ago is re-routed and checked like the restart check (90%+ of spots within 0.3 m, none over 0.75 m); if not, it is regraded and repainted.
- **Litter (v0.15):** when there's nothing to repair or grade, he picks up stackable ItemDrops within Radius of the shack that have lain [Maintenance] LitterAgeSeconds (120 s) with no player within 6 m (ward-respecting), into hands + pouch slots, then stores each slot like a gatherer (GatherScan.FindChestFor, ChestGuard-safe Deposit). No chest takes it: dropped on a pile at the junction nearest the middle of all stops, marked `npcmod_litterpile` so he never picks it up again. [Maintenance] Litter = false turns it off.
- **Paths:** stops = where each of your shops' and homes' (`Home:` signs, v0.15) entrances reaches the ground (doors; no door: the foot of each flight of stairs; else the worker's spot facing out), the shack, and signs reading `Path`, all within Radius. Entrances whose exits end close together (JunctionMerge 15 m) share a **junction** at the middle of their exits (kept JunctionDistance 5 m from them and clear of buildings); each entrance gets a short path to its junction and junctions are linked as a nearest-neighbour tree, never entrance to entrance; each link leaving each entrance straight out for ExitLength (3 m), then routed (A*, 1 m grid) around buildings (BuildingGap 2.5 m clear; any piece, including world-spawned ruins, since v0.17.2), big rocks (MineRock/MineRock5) and water over the easiest ground (climbing and >30% steps cost extra), not the shortest way; PathWidth (2 m), following the existing ground smoothed over PathSmoothing (6 m) either way (level across the width), never raised into pieces within 3 m (chests, walls, stairs; foundation posts are fine), graded in full passes (each spot one fill/cut/level per pass, up to PathPasses 6, planned when the route is made), spots that stop moving are left as they are, at most PathMaxChange (2 m) cut/fill, with the build Leveler ([Build] LevelSecondsPerSpot per pass), each spot checked at 5 points against the grade line (0.12 m tolerance; big misses raised/dug, small ones smoothed), then the whole path re-checked up to 3 rounds, and painted as a dirt path (PaintPaths). Skips spots under buildings, in water, or in someone else's ward. Re-checks stops every 30 s.
- Finished paths survive restarts (v0.12.2): their keys are saved on the shack sign (ZDO `npcmod_pathsdone`); after routing, a path already marked done, or whose ground is within 0.3 m of the new profile at 90%+ of spots (none over 0.75 m), is accepted without work. `paths redo` clears the saved list.
- `npc <name> paths [redo|show|hide]` (show/hide = temporary debug signs marking junctions, entrances, exit ends and route points).

## Farmer (v0.17)

- **Farm:** a `Shop: <name> - farmer` sign (also `farm`, `farming`, `farmhand`, `field`, `fields`, `crops`, `grower`, `gardener`), or a shop with a Cultivator, Scythe or any item whose prefab name contains "pitchfork" on an item/armor stand (Upkeep.HasStandItem). Detection order: Hammer stand (maintenance), farm tool stand (farmer), cooking stations (cook), repair stations (repairman). `npc <name> work`. Tends the owner's fields (Field signs the owner built) within [Farm] FieldRange (150 m, max 200) that are nearest this farm.
- **Field:** sign `Field: <crop>` hung on a fence run closing >=3 sides, max [Farm] MaxFieldSize (40 m, 4-80). Fence = player-built pieces whose prefab name contains fence, stake, palisade or wall (not roof walls, wall hangings, torches, doors or chests). Crop word = harvested item ("carrots" plants carrot seeds; "carrot seeds" plants carrots). Geometry (Shops/Farm.cs): BFS over connected fence for the box, unconnected fence nearby only blocks, 0.5 m raster, flood fill from beside the sign, grid centered in the field's own box. Spacing CropSpacing (1.6) x grow radius / BushSpacing 2 / WildSpacing 1, FenceGap 0.5. Cultivate free (Leveler.Cultivate, `cultivate_v2`).
- **Biomes:** crops follow the plant's vanilla biome list, and don't grow in Mountain/Deep North (cold) or Ashlands (heat) unless the plant tolerates it (Farm.BiomeProblem); the farmer won't plant such a field and says why.
- **Payment:** chests whose sign starts with "Pay" (`Pay`, `Payment`, `Paid`; ChestTags.FarmPay); fields assigned evenly (Farm.Assign, prefers a chest already holding the pay item); signs rewritten with needs, field problems in red on the first one. Crops: the plant's vanilla cost per plant per round; bushes: BushPayment (50) per bush once, BushYield (3x vanilla) when the farmer picks; wild pickables (cooking items/food, no meat, eggs or trophies): 1 per plant per round, SurplusPercent (30) extra when the farmer picks, grow WildGrowMinutes (60). Partial payment plants partially.
- **Stuck crops:** a crop not grown [Farm] StuckMinutes (30) after its slowest vanilla grow time is pulled up; the farmer keeps its payment for replanting and skips that spot for an hour.
- **Wild seedlings:** records on the field sign ZDO (`npcmod_farm_seed`), shown as full-size server-owned marker pickables that can't be picked (Patches PickPrefix); orphaned markers are adopted.
- **Harvest:** tops up Payment chests for any field needing that item (own field first), rest to `Yield`/`Harvest` chests (ChestTags.FarmYield), whose signs list contents (top 6). Yield full: told once, retry after 60 s. Gatherers skip pickables inside fields.
- `npc fields <name>` (name after `fields`); admin `npc ripen <crop|all>` (fields within 100 m).

## Beehives (v0.10.1)

- Gatherers empty beehives straight into their hands (`npc gather honey`, or plain `npc gather`), taking as much as fits; the hive keeps the rest.

## Surrender and recruiting (Phase 2)

Fight an eligible creature. The first time its health drops below 20% with a player within 30 m, it rolls once (25% by default). On success it stops attacking, freezes facing the nearest player, says "I yield!" and nearby players get a HUD message. Type `recruit` within 60 s (within 10 m) to take it in. Otherwise it says so and goes back to fighting (or flees and despawns, if configured). A creature that failed its roll never rolls again. A one-hit kill is just a kill.

**Weighted capacity.** Each recruit uses its weight: per biome, the weakest enemy is 1 and the strongest is 5 (e.g. Greydwarf 1, Troll 5, Leech 1, Abomination 5). Each player has capacity 5, plus 5 per boss the world has defeated. `npc list` shows `Capacity used: 4/10` and each recruit's weight. The full table is `[Recruit] Weights`; unlisted creatures (e.g. from other mods) use `DefaultWeight` (3). Unknown names in the table are logged as a warning at startup.

**Tameable creatures are never recruitable** (anything with vanilla `Tameable`: Boar, Wolf, Lox, Hen, Asksvin...). The mod never touches them, so vanilla taming is unchanged.

Config sections `[Surrender]` and `[Recruit]` in `valheimnpcs.serverside.cfg`:

| Key | Default | Meaning |
|---|---|---|
| Surrender `Chance` | 0.25 | Roll chance for any eligible creature |
| Surrender `ChanceOverrides` | (empty) | e.g. `Greydwarf:0.4,Troll:0.05,Dverger:0` |
| Surrender `HealthThreshold` | 0.2 | Fraction of max health that triggers the roll |
| Surrender `HealthThresholdOverrides` | weak creatures 0.4-0.5 | e.g. `Greydwarf:0.4,Greyling:0.5`; weak creatures need a bigger window or most hits skip past it |
| Surrender `ScanRadius` | 30 | Only creatures this close to a player are checked |
| Surrender `Timeout` | 60 | Seconds to type `recruit` |
| Surrender `TimeoutAction` | Fight | `Fight` (back to normal AI) or `Flee` (runs off and despawns) |
| Surrender `RecruitablePrefabs` | (empty) | Whitelist; empty = any non-boss, non-tameable MonsterAI creature |
| Recruit `Radius` | 10 | `recruit` range |
| Recruit `CaptorOnly` | false | Only the player nearest the creature when it surrendered may recruit it |
| Recruit `BaseCapacity` | 5 | Capacity per player; -1 = no limit |
| Recruit `BossCapacityBonus` | +5 per boss | `defeated_eikthyr:5,defeated_gdking:5,...` |
| Recruit `Weights` | per-biome 1-5 table | `Prefab:weight,...` |
| Recruit `DefaultWeight` | 3 | Weight for creatures not in the table |

How it works: the client that owns a creature writes its `health` and `max_health` into the ZDO, which syncs to the server. The server checks those twice a second. A surrendered creature is claimed by the server exactly like a recruit, so no client runs its AI. Because the server owns it, it can't be damaged while surrendered.

## Install

Dedicated server only, with BepInEx (`denikson-BepInExPack_Valheim`). Put `ValheimNpcs.dll` in `BepInEx/plugins/ValheimNpcs/`. Players need nothing installed.

Config appears at `BepInEx/config/valheimnpcs.serverside.cfg` after first run. Blueprints live in `BepInEx/config/ValheimNpcs/blueprints/`.

## How it works

**The problem.** Creature AI runs only on the ZDO owner, and the server normally hands creature ZDOs to the nearest client. A dedicated server also has no GameObjects or terrain for most of the world, so it can't run vanilla AI itself.

**Approach: server-owned kinematic puppet.**
- Recruiting stores custom keys on the creature's ZDO (`npcmod_recruited`, `npcmod_leader`, `npcmod_behavior`). Vanilla clients ignore them, and they persist in the world save.
- The server keeps ownership of recruited ZDOs (Harmony prefix on `ZDO.SetOwner`, plus a per-tick re-claim). Since no client owns them, no client runs MonsterAI on them; they only fight when their combat order says so (v0.5). That is the "custom recruited behavior" base.
- Every tick (10 Hz) the server runs the NPC's behavior, which moves it by writing position, rotation, velocity and the `forward_speed` anim param straight into the ZDO. Clients render it like any creature they don't own.
- Chat is read server-side by peeking at the routed `Say` (normal) and `ChatMessage` (shout) RPCs before vanilla handles them. Clients send those to the server because of the chat relay entry above. Nothing else new is sent to clients except the vanilla `ShowMessage` RPC and, for speech bubbles, the vanilla `ChatMessage` RPC with a per-NPC sender id (so several NPCs can talk at once).
- The server keeps the recruit state in memory and re-writes the ZDO keys every tick, so a client update that lands just before the server takes ownership can't un-recruit the NPC.

**Extending it.** A new action is one class implementing `INpcBehavior` (Enter/Tick/Exit), registered in `BuiltInBehaviors`, plus one line exposing it as a chat command: `CommandRouter.RegisterSub(new SetBehaviorCommand("guard", "guard", "..."))`. Recruitment calls `NpcManager.Recruit(zdo, peer)`; surrender lives in `Surrender/SurrenderManager.cs`.

## Multiplayer and persistence (Phase 4)

- **Recruits belong to a character**, not a Steam account (owner key `p:<playerID>` from the player's ZDO). Alts don't share recruits, and capacity is per character. Recruits from before 0.4 (stored by Steam id) move to the first character of that account that logs in.
- **Names.** Each recruit gets a random name when recruited (`npc name` changes it). The name shows on its health bar for vanilla clients (vanilla `overrideHoverName` key), in speech bubbles, `npc list` and messages. Commands can target one recruit by name.
- **Owner offline** (`[Multiplayer] OfflineProtection`): the recruit takes no damage and is untamed while its owner is offline, so wild monsters of its own kind ignore it (monster factions that fight each other in vanilla still may, harmlessly). Its health bar shows "Name (resting)". When the owner's character is back, it's tamed again; followers teleport to the owner as before.
- **Other players** can't command your recruits. `npc give` transfers one. Only players with PvP on can hurt someone else's recruit, and only if its owner has PvP on too (`[Multiplayer] PvpDamage`). You can never hurt your own.
- Everything is stored on the creature (`npcmod_*` ZDO keys) in the world save; no extra files.

## Real bodies (Phase 3)

While a player is within `[Bodies] PlayerRange` (100 m), each recruit and surrendered creature gets a **real body**: the server loads the 3x3 zones (about 190 m square) around it, including terrain edits and buildings, and creates the actual creature there, owned by the server. That gives vanilla physics and collisions, correct ground height, swimming, flying, health, damage, death and loot.

- The body's `MonsterAI.UpdateAI` is replaced for our NPCs (Harmony prefix): no vanilla targeting; vanilla attacks only while its combat order has it fight a target the mod chose. It executes the NPC's movement intent with BaseAI's own `MoveTo` (navmesh pathfinding), falling back to `MoveAndAvoid` when there's no path. Health regenerates as vanilla.
- Recruits carry the vanilla `tamed` flag (`[Recruit] MarkAsTamed`): wild monsters see them as player-side and attack them, and players can't hit them outside PvP. What they do about it depends on their combat order (v0.5).
- A recruit that dies is gone for good and drops normal loot. Its leader gets "Your X has died."
- Surrendered creatures can be hit and killed, after a grace period of `[Surrender] InvincibleSeconds` (default -1 = invincible for the whole surrender; a number = seconds) that protects them from hits already in flight. Timeout `Flee` makes the body actually run away before it despawns.
- Follow: walks, runs past `RunDistance`, uses pathfinding, and teleports next to you when more than `TeleportDistance` (60 m) away (portals) or stuck for `StuckTeleportSeconds` (8 s). A teleport removes the body, moves the ZDO, waits for terrain there to load, then the body is re-created.
- Far from every player a recruit has no body and is frozen, like any vanilla creature. If a body doesn't appear within `FallbackDelay` seconds, the Phase 1 puppet movement is used.
- `npc list` shows each recruit's HP, or "no body (far away)".
- `[Bodies] Enabled = false` restores Phase 1 behavior.

Code: `Sim/SimArea.cs` (area loading, `ZNetScene.CreateDestroyObjects` replacement), `Sim/Bodies.cs` (AI replacement, death hook), `Movement/Motor.cs` (body or fallback).

## Known limits of the Phase 1 approach

(Phase 1 notes below apply only when a recruit has no body.)

- **No physics on the server.** Ground height comes from the terrain collider if the server has that zone loaded, otherwise the player's height when close by, otherwise generated terrain height. Expect floating or sinking over terraformed ground or buildings when far from the leader, and walking through walls or water.
- **Captor = nearest player.** The server doesn't see who dealt the damage (the attacker usually owns the creature, so the hit never passes through the server).
- **Recruits without a body are invulnerable.** Damage RPCs go to the ZDO owner (the server), which has no instance to apply them to.
- **Dedicated servers only.** On a listen server the host is also a client and would run vanilla AI.
- Commands are visible in chat to everyone nearby.
- **Server CPU.** Each area with a recruit costs the server roughly what one extra player's surroundings cost a client (physics + navmesh), but no rendering.
