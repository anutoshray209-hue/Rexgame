# Rexgame — Open-Source Game Development Tools

**Rexgame** is an open-source collection of game development tools, utilities, and resources for indie game developers who want to build, prototype, and ship games faster.

Created and maintained by indie game developer **Anutosh Vikram** ([@anutoshray209-hue](https://github.com/anutoshray209-hue)), Rexgame is a home for practical gamedev tools, experiments, and reusable code.

## About Rexgame

Indie game development means wearing many hats — programming, design, art, testing, and shipping. Rexgame aims to reduce that friction with small, focused, open-source tools that solve real game development problems.

## Features

- Open-source game development tools and utilities
- Rapid prototyping helpers for indie games
- Reusable code and resources for gamedev workflows
- Developer tools for building and testing games
- Community-driven improvements and contributions welcome

## Who Is Rexgame For?

- Indie game developers
- Game development students and hobbyists
- Developers prototyping new game ideas
- Open-source contributors interested in gamedev

## Getting Started

1. Clone the repository:

   ```bash
   git clone https://github.com/anutoshray209-hue/Rexgame.git
   ```

2. Explore the tools and resources in this repository.
3. Follow the instructions in each tool's folder or documentation as new tools are added.

## Roadmap

- [ ] Core game development utilities
- [ ] Prototyping templates and examples
- [ ] Documentation and tutorials
- [ ] Community contributions and feedback

See [ROADMAP.md](ROADMAP.md) for planned work.

## Contributing

Contributions are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) before opening an issue or pull request.

## Keywords

Game development, gamedev, indie game, game tools, game engine utilities, prototyping, developer tools, open source.

## License

Rexgame is open source and available under the [MIT License](LICENSE).

## Maintainer

**Anutosh Vikram** — indie game developer building open-source game tools.

- GitHub: https://github.com/anutoshray209-hue
- Repository: https://github.com/anutoshray209-hue/Rexgame

## Game Tools (Python)

Real, runnable tools in the [`tools/`](tools/) folder — no dependencies except where noted:

| Tool | What it does | Example |
| --- | --- | --- |
| `tools/level_generator.py` | Procedural dungeon level generator (ASCII or JSON) | `python tools/level_generator.py --seed 42` |
| `tools/loot_table.py` | Weighted loot table + dice roller (e.g. 2d6+3) | `python tools/loot_table.py --rolls 5` |
| `tools/name_generator.py` | Character, item and place name generator | `python tools/name_generator.py --type item` |
| `tools/color_palette.py` | Color palettes for game art and UI | `python tools/color_palette.py --base '#3a86ff'` |
| `tools/sprite_sheet.py` | Slice sprite sheets into frames (needs Pillow) | `python tools/sprite_sheet.py hero.png --frame-width 32 --frame-height 32` |

Run the tests:

```bash
python -m unittest discover -s tests
```
