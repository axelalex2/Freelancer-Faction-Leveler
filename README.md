# Freelancer Faction Leveler

This python repository is the basis of the Freelancer Faction Leveler Mod,
which can rebalance the strength of all major factions.
Selection is based off of the different ship progressions in the game, e.g. Bounty Hunter ships are a single group.

You need at least version 1.4 of the Freelancer Mod Manager (FLMM) to run this mod.
Full builds of the mod can be found [here](https://github.com/axelalex2/Freelancer-Faction-Leveler/releases).

## Currently supported

- Playable ships
    - Armor
    - Cargo
    - Energy levels
    - Equipment mount classes (Guns, Turrets, Shield)
    - Infocards
    - \# Nanobots/Batteries
    - Price
    - Rank requirement
    - Standard ship equipment upon buying
    - Wing strength
- NPC ships (all Gunboats + Nomad Fighter)
    - Armor
    - Shield class

Not yet supported:
- Weapons

Not (yet) included:
- Ship handling

Unchanged:
- Additional equipment
    - M, CM, CD/T
    - Missiles
    - Shields
    - Thrusters
- Battleships and Cruisers (they already are equally strong across factions)
- Civilian Transports, Trains etc.

Known Issues:
- Mission loadouts are not adjusted
- Order shield is not adjusted
- Shield classes of loadouts can be higher than the max allowed Shield class of the ship
- Wings of Pirate ships are unadjusted relative to the ships `hit_pts` (they are not uniquely identifiable)

## Repo Structure

| file/folder     | description                                                   |
|-----------------|---------------------------------------------------------------|
| `build/`        | output folder of `script.xml`                                 |
| `compile/`      | python backend to build the `script.xml`                      |
| `config/`       | holds config yamls define levels, groups, ship stats and more |
| `ini_original/` | original & readable FL-INIs, relevant for this mod            |
| `templates/`    | jinja2 template files used to generate `script.xml`           |
| `tests/`        | tests for the python backend                                  |
| `tools/`        | python scripts to collect data from FL-INIs quickly           |
| `compile.py`    | main script to build `script.xml`                             |

The `config/main.yaml` defines:
- strength levels
- major factions

Other configs, like `config/ships.yaml` define:
- the relation of groups to the items
- INI changes of simple attributes
- stat factors, ranges and types.

For factors, there are only 3 options: `lin`, `exp` and `exp100`.
The last is `exp` but rounding to the next 100.

Ranges define the absolute lower and upper bound for all stats,
as to not make the stats unreasonable (e.g. `hit_pts = 0`, which either means instant destruction or invincibility),
or even break the game by data overflows/underflows.

Types define how different stat fields should be handled,
e.g. the amount of guns and turrets is dynamic for different ships,
so they received the `list[int]` type.
Supported types are defined in the function `compile.stats._apply_stat_type()`.

If you want to balance the ships yourself,
you can edit the ship config yamls in the `config/ships/*` folders.

## Building

To build the `script.xml` for the FLMM, simple execute the `compile.py` with python3.

To run the unittests, execute `python -m unittest`.

To run one of the tool scripts, execute it as a module, e.g. `python -m tools.list_weapon_groups`

## Tools

For information on how the INI files are actually structured, visit [The Starport](https://the-starport.com/wiki/ini-editing/).

## Contribute

If you found a bug, find some issue in the balancing or want to contribute yourself to the development,
feel free to do so by opening issues or create pull requests.