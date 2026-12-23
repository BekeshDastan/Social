FROM golang:1.25-alpine AS builder
WORKDIR /src
COPY go.work* ./
COPY gen/go/ gen/go/
COPY backend/ backend/
COPY gateway/ gateway/
RUN set -eu; mkdir -p /out; \
    for svc in user post chat notification story; do \
        CGO_ENABLED=0 go build -ldflags="-s -w" -o /out/$svc ./backend/$svc/cmd; \
        cp -r backend/$svc/migrations /out/$svc-migrations; \
    done; \
    CGO_ENABLED=0 go build -ldflags="-s -w" -o /out/gateway ./gateway/cmd

FROM alpine:3.22
RUN apk add --no-cache openssl
WORKDIR /app
COPY --from=builder /out/ ./
ENTRYPOINT ["sh","-ec","if [ \"$1\" = user ]; then openssl ecparam -name prime256v1 -genkey -noout -out /tmp/private.pem; openssl ec -in /tmp/private.pem -pubout -out /tmp/public.pem; fi; if [ \"$1\" != gateway ]; then ln -sfn /app/$1-migrations /app/migrations; fi; exec /app/$1","lab"]
