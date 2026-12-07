# python app project

- this is an example using python 3.11 with mise tool

## setup

- create a mise.toml file

```sh
[tools]
python = "3.11"

[env]
_.python.venv = { path = ".venv", create = true }
```

- run mise

```sh
mise trust
mise install
```

