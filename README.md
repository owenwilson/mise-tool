# mise tool

- version control tool for Python, Node.js, and Terraform; useful for CI/CD

## setup

- install mise on linux

```sh
curl -fsSL https://mise.run | sh
```

- output

```sh
mise: selected 2026.12.2 (minimum release age: 24h)
mise: installing mise...
######################################################################## 100.0%
mise: installed successfully to /home/user/.local/bin/mise
mise: run the following to activate mise in your shell:
echo "eval \"\$(/home/user/.local/bin/mise activate bash)\"" >> ~/.bashrc

mise: run `mise doctor` to verify this is set up correctly
```

## run example

- example

```sh
[tools]
node = "24"

[env]
NODE_ENV = "development"
```

```sh
mise exec -- node -p process.env.NODE_ENV
```

- run tasks

```sh
mise run hello
```

## check what mise selected

```sh
mise config ls
```

```sh
mise ls --current
```

```sh
mise tasks ls
```

## activate mise

- activate mise in your interactive shell, you need vim ~/.bashrc

```sh
eval "$(~/.local/bin/mise activate bash)"
```

```sh
cd node-app
node --version
```

- output

```sh
v24.23.0
```

## mise global configuration

- to use a version outside any project, set a personal default with `mise use --global node@24`
- It write `~/.config/mise/config.toml`, and project configuration overrides it.

```sh
mise use --global node@24
```

## check errors

- check your mise setup for problems

```sh
mise doctor
```

- output

```sh
settings:
mise WARN  mise version 2026.12.3 available
mise WARN  To update, run mise self-update

1 warning found:

1. new mise version 2026.12.3 available, currently on 2026.12.2

No problems found
```

- print the report as JSON

```sh
mise doctor --json
```

- print the directories mise adds to PATH

```sh
cd node-app
mise doctor path --full
```

## project diagnostics

- 

```sh
cd project-diagnostics
mise doctor project
```

- output

```sh
mise WARN ~/project-diagnostics/mise.toml is not trusted, run `mise trust` to enable it
```

- run `mise trust`

```sh
mise trust
```

- results are listed by check name.

```sh
mise doctor project
FAIL openssl: OpenSSL development files are discoverable
  Command exited with exit status: 127

0 passed, 1 failed
```

- parse a single command

```sh
mise exec -- test -f exampe_file.txt 
```

## run checks in CI

- run: mise install
- run: mise doctor project

## examples

- check out [mise node project](./node-app/README.md)
- check out [mise python project](./python-app/README.md)

## references

-  dev tools, env vars, and tasks in on CLI [mise](https://mise.jdx.dev/)
