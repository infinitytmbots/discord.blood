FROM golang:1.26-bookworm AS build
WORKDIR /fake
COPY go.mod go.sum ./
RUN go mod download
COPY *.go ./
RUN CGO_ENABLED=0 go build -o /fake/fake .
FROM scratch
COPY --from=build /fake/fake /fake
ENTRYPOINT ["/fake"]
