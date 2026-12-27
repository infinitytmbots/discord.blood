FROM rust:1.97-bookworm AS build
WORKDIR /bot
COPY Cargo.toml Cargo.lock ./
COPY src src
RUN cargo build --release --locked
FROM debian:12-slim
RUN apt-get -qq update && apt-get -qq install -y ca-certificates libssl3 >/dev/null
COPY --from=build /bot/target/release/bench /bot/bench
ENV DISCORD_TOKEN=MTEwMDAwMDAwMDAwMDAwMDAwMQ.bench0.not-a-real-token
CMD ["/bot/bench"]
