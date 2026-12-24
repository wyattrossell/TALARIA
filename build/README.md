# Build

All builds run inside the container defined in `Containerfile`.

| Command | What it does |
|---|---|
| `make container` | Builds the container image `helios-build` |
| `make versions` | Prints the versions of the build tools inside the container |

Both need Docker or Podman. Set `ENGINE=podman` to use Podman.

The container pins its base image by digest and its packages by Debian snapshot date, so it installs the same tool versions whenever it is built.
