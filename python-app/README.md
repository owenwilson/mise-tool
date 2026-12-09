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
mise install --locked
mise lock --platform linux-x64
```

## python pip

- install packages

```sh
pip install -r requirements.txt
```

- list all installed packages

```sh
pip freeze > requirements.txt
```

- uninstall package

```sh
pip uninstall <any package name>
```

## flask test

- flask commands

```sh
flask run
```

```sh
flask run --debug
```

```sh
flask run --host=0.0.0.0
```

- run flask with https

```sh
flask run --debug --cert=cert.pem --key=key.pem --host=0.0.0.0
```

## self-signed

Explanation:

- x509 → Creates a self-signed certificate.
- newkey rsa:2048 → Generates a 2048-bit RSA key.
- keyout key.pem → Saves the private key to key.pem.
- out cert.pem → Saves the certificate to cert.pem.
- days 365 → Certificate is valid for 1 year.
- nodes → No password required for the private key.

```sh
./renew_cert.sh
```

## podman

- run compose yml

```sh
podman-compose up -d
```

- use podman exec

```sh
podman exec -it mysql-test-dev /bin/bash
```
 
## references

- officila documentation [flask python](https://flask.palletsprojects.com/en/stable/)
- check out [flask ssl self-signed](https://medium.com/@vaklinov81/how-to-create-a-development-tls-certificate-for-your-flask-app-1e19ff860dc0)
- check out [python flask](https://www.socketxp.com/iot/remote-access-python-flask-app-from-internet/)
- check out [mise lock](https://mise.jdx.dev/dev-tools/mise-lock.html#lockfile-mise-lock)

