# BIND - DNS Server

`ueniueni/docker-bind9` provides the BIND 9 DNS server from the ISC stable
branch in a minimal `FROM scratch` image built from Ubuntu 24.04.

## Usage

Publish both DNS ports (the image declares only `EXPOSE 53/udp`):

    docker run --rm -p 53:53/udp -p 53:53/tcp ueniueni/docker-bind9

`named` reads `/etc/bind/named.conf`. The image ships the BIND package's
default configuration. The declared volumes are `/etc/bind`, `/var/cache/bind`,
`/var/log/named`, `/var/usr/share/geoip` and `/var/bind`.

Set the `COMMAND_OPTIONS` environment variable to replace the default options
(`-f`). Include `-f` or `-g` to keep `named` running in the foreground. On hosts
without IPv6, use `COMMAND_OPTIONS="-f -4"`; without it, recursive lookups
returned SERVFAIL in testing.

    docker run --rm -p 53:53/udp -p 53:53/tcp -e COMMAND_OPTIONS="-f -4" ueniueni/docker-bind9

**Warning:** At startup, the entrypoint runs `chown -R bind:bind` and
`chmod -R o-rwx` on `/var/bind`, `/etc/bind`, `/run/named`, `/var/log/named`
and `/var/cache/bind`. This changes ownership and permissions of bind-mounted
host files.

## Releasing a new image

First, build the image:

    make build

Finally, release the image:

    make release

Run image
   
    make run
