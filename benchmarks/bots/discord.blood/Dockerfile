# Built from the root of the repository, with the library as it is there.
FROM ubuntu:24.04 AS build
RUN apt-get -qq update && apt-get -qq install -y clang lld curl ca-certificates git >/dev/null
ARG TARGETARCH
RUN v=0.0.26; case "$TARGETARCH" in arm64) a=linux-arm64;; *) a=linux-x86_64;; esac; cd /tmp \
 && curl -fsSLO https://github.com/anomalyco/blood/releases/download/v$v/blood-$v-$a.tar.gz \
 && curl -fsSLO https://github.com/anomalyco/blood/releases/download/v$v/SHA256SUMS.txt \
 && grep "  blood-$v-$a.tar.gz\$" SHA256SUMS.txt | sha256sum -c - && mkdir -p /opt/blood && tar -xzf blood-$v-$a.tar.gz -C /opt/blood
ENV PATH=/opt/blood:$PATH NO_COLOR=1 BLOOD_CPU=generic
WORKDIR /src
COPY discord discord
COPY benchmarks/bots/discord.blood bench
COPY workspace.blood ./
RUN sed -i 's/members: .*/members: ["discord", "bench"]/' workspace.blood && blood pkg lock && blood build bench.main --release -o /bot/bench
FROM ubuntu:24.04
COPY --from=build /bot/bench /bot/bench
ENV DISCORD_TOKEN=MTEwMDAwMDAwMDAwMDAwMDAwMQ.bench0.not-a-real-token
# As in the guide: see docs/guides/hosting.md.
ENV MALLOC_TRIM_THRESHOLD_=131072
CMD ["/bot/bench"]
