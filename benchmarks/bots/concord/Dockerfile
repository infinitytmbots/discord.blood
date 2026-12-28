FROM debian:13-slim AS build
RUN apt-get -qq update && apt-get -qq install -y gcc make git ca-certificates libcurl4-openssl-dev >/dev/null
RUN git clone -q --depth 1 -b v2.4.0 https://github.com/Cogmasters/concord.git /concord
RUN CFLAGS=-O3 make -C /concord >/dev/null && make -C /concord install >/dev/null
COPY main.c /bot/
RUN gcc -O3 -o /bot/bench /bot/main.c -ldiscord -lcurl -pthread
FROM debian:13-slim
RUN apt-get -qq update && apt-get -qq install -y ca-certificates libcurl4t64 >/dev/null
COPY --from=build /bot/bench /bot/bench
ENV DISCORD_TOKEN=MTEwMDAwMDAwMDAwMDAwMDAwMQ.bench0.not-a-real-token
COPY config.json /bot/
# Concord only reads the token from its file.
RUN sed -i "s/DISCORD_TOKEN/$DISCORD_TOKEN/" /bot/config.json
CMD ["/bot/bench"]
