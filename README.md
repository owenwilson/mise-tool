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

## RUN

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

## references

-  dev tools, env vars, and tasks in on CLI [mise](https://mise.jdx.dev/)
