#!/usr/bin/env bash
set -o errexit
set -o nounset
set -o pipefail

# Country Name (2 letter code) [AU]:US
# State or Province Name (full name) [Some-State]:California
# Locality Name (eg, city) []:San Francisco
# Organization Name (eg, company) [Internet Widgits Pty Ltd]:MyCompany
# Organizational Unit Name (eg, section) []:Development
# Common Name (eg, YOUR name or your server's hostname) []:localhost
# Email Address []:

openssl req -x509 -newkey rsa:2048 -keyout key.pem -out cert.pem -days 365 -nodes
echo "New TLS Certificate Generated!"
