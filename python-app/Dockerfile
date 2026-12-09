FROM alpine:3.25.0 AS builder 

#RUN apk add --no-cache curl ca-certificates bash git
RUN apk add --no-cache \
    curl ca-certificates bash git \
    build-base \
    libffi-dev \
    openssl-dev \
    bzip2-dev \
    zlib-dev \
    xz-dev \
    readline-dev \
    sqlite-dev \
    tk-dev \
    ncurses-dev \
    gdbm-dev \
    linux-headers

#ENV MISE_INSTALL_PATH="/usr/local/bin/mise"
#ENV MISE_DATA_DIR="/mise"
#ENV MISE_CONFIG_DIR="/mise"
#ENV PATH="/mise/shims:/usr/local/bin:$PATH"

RUN addgroup -S appgroup && adduser -S appuser -G appgroup -s /bin/sh

USER appuser

WORKDIR /home/appuser

ENV PATH="/home/appuser/.local/share/mise/shims:/home/appuser/.local/bin:$PATH"

# .tool-versions* ./
# COPY ./mise.toml ./mise.lock
COPY --chown=appuser:appgroup ./mise.toml ./mise.lock ./

RUN curl -fsSL https://mise.run | sh

RUN mise trust && mise install

FROM alpine:3.25.0

RUN apk add --no-cache ca-certificates libstdc++ libgcc

RUN addgroup -S appgroup && adduser -S appuser -G appgroup -s /bin/sh

COPY --from=builder --chown=appuser:appgroup /home/appuser/.local /home/appuser/.local
#COPY --from=builder /usr/local/bin/mise /usr/local/bin/mise
#COPY --from=builder /mise /mise

USER appuser

ENV PATH="/home/appuser/.local/share/mise/shims:/home/appuser/.local/bin:$PATH"
#RUN echo 'eval "$($HOME/.local/bin/mise activate sh)"' > /home/appuser/.shinit
#RUN echo 'eval "$($HOME/.local/bin/mise hook-env -s bash)"' > /home/appuser/.shinit
RUN echo 'eval "$($HOME/.local/bin/mise hook-env -s bash | grep -v "^typeset")"' > /home/appuser/.shinit
ENV ENV="/home/appuser/.shinit"
#ENV MISE_DATA_DIR="/mise"
#ENV MISE_CONFIG_DIR="/mise"
#ENV PATH="/mise/shims:/usr/local/bin:$PATH"

WORKDIR /home/appuser

COPY --chown=appuser:appgroup . .

RUN mise trust

RUN mise install

RUN pip install -r requirements.txt

EXPOSE 5000

# CMD ["mise", "exec", "--", "sh", "-c", "echo 'ready for tests'"]
CMD ["mise", "run", "prod"]

