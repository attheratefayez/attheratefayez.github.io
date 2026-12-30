# attheratefayez.github.io

[![Deploy site](https://github.com/attheratefayez/attheratefayez.github.io/actions/workflows/deploy.yml/badge.svg)](https://github.com/attheratefayez/attheratefayez.github.io/actions/workflows/deploy.yml)

Hi, I am **Fayez** (Faizur Rahman Labib), a robotics engineer and M.Sc. student in Mechatronics Engineering at KUET. This is the source of my website, where I keep my robotics projects and write about C++ and ROS 2.

**Visit it at [attheratefayez.github.io](https://attheratefayez.github.io)**, or go straight to the [projects](https://attheratefayez.github.io/projects/) or the [blog](https://attheratefayez.github.io/blog/).

## Code that grows with the article

When I explain a piece of code, I like to build it up one step at a time. So this site has a small Jekyll plugin, [`staged-code.rb`](_plugins/staged-code.rb), that shows the code as it stands in each section. New lines stand out and older ones are dimmed.

![The same ring buffer at stage 1 and at stage 2, where the older lines are dimmed](readme_preview/staged-code.png)

**1. Mark the stages** with comments in a single source file, such as `_code/counter.cpp`:

```cpp
// @stage 1
class Counter {
public:
    void add() { ++count_; }
    // @stage 2
    void reset() { count_ = 0; }
    // @stage 1

private:
    int count_ = 0;
};
```

**2. Show a stage** in the article:

```liquid
First, a counter that only goes up.

{% stage counter.cpp 1 %}

Now let it start over.

{% stage counter.cpp 2 %}
```

- A marker applies until the next one. Lines before the first marker belong to stage 1.
- `@stage 1-2` shows lines in stages 1 and 2 and then drops them, for code that gets replaced later. A file that does this no longer compiles as it is.
- Hovering over a block brings the dimmed lines back to full strength.
- Any language the site can highlight works, and the markers never show up in the article.
- Commit the article and its `_code/` file together, because the build fails if the file is missing.

## Run it locally

```bash
docker compose up
```

Then open [localhost:8080](http://localhost:8080). Pages rebuild when a file changes.

## Where things are

| Path         | Contents                              |
| ------------ | ------------------------------------- |
| `_posts/`    | Blog articles                         |
| `_projects/` | Project pages                         |
| `_pages/`    | About, projects, gallery and the rest |
| `_code/`     | Staged source files used in articles  |
| `_plugins/`  | Jekyll plugins                        |

Every push to `main` that touches the site is built and published by GitHub Actions.

## Credits

Built on the [al-folio](https://github.com/alshedivat/al-folio) theme by Maruan Al-Shedivat and contributors, under the [MIT License](LICENSE). Theme documentation is in [INSTALL.md](INSTALL.md), [CUSTOMIZE.md](CUSTOMIZE.md) and [FAQ.md](FAQ.md).
