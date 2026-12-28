FROM debian:13-slim AS build
RUN apt-get -qq update && apt-get -qq install -y g++ cmake make git ca-certificates libssl-dev zlib1g-dev >/dev/null
RUN git clone -q --depth 1 -b v10.1.7 https://github.com/brainboxdotcc/DPP.git /dpp
ARG JOBS=4
RUN cmake -S /dpp -B /dpp/build -DCMAKE_BUILD_TYPE=Release -DBUILD_VOICE_SUPPORT=OFF -DDPP_BUILD_TEST=OFF -DRUN_LDCONFIG=OFF >/dev/null \
 && cmake --build /dpp/build -j $JOBS >/dev/null && cmake --install /dpp/build --prefix /usr >/dev/null
COPY main.cpp /bot/
RUN g++ -std=c++20 -O3 -o /bot/bench /bot/main.cpp -ldpp && mkdir /out && cp -L $(ldd /bot/bench | awk '/libdpp/ {print $3}') /out/
FROM debian:13-slim
RUN apt-get -qq update && apt-get -qq install -y ca-certificates libssl3t64 zlib1g >/dev/null
COPY --from=build /out/ /usr/lib/
COPY --from=build /bot/bench /bot/bench
ENV DISCORD_TOKEN=MTEwMDAwMDAwMDAwMDAwMDAwMQ.bench0.not-a-real-token
CMD ["/bot/bench"]
