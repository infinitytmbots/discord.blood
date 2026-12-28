FROM mcr.microsoft.com/dotnet/sdk:10.0 AS build
WORKDIR /bot
COPY bench.csproj packages.lock.json ./
RUN dotnet restore --locked-mode
COPY Program.cs ./
RUN dotnet publish -c Release --no-restore -o /out
FROM mcr.microsoft.com/dotnet/runtime:10.0
COPY --from=build /out /bot
ENV DISCORD_TOKEN=MTEwMDAwMDAwMDAwMDAwMDAwMQ.bench0.not-a-real-token
CMD ["dotnet", "/bot/bench.dll"]
