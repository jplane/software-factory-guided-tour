FROM mcr.microsoft.com/dotnet/sdk:8.0-noble@sha256:3d5cad4bb76fd0130aefd6c629f7267c4aad40cccc86f7fbd1c81e277b58493b AS dotnet8
FROM mcr.microsoft.com/dotnet/sdk:10.0-noble@sha256:1c547a334138af68cb39bc40ac7cb312d805818994691ac7bd4548340947a0fa

COPY --from=dotnet8 /usr/share/dotnet/host/fxr/ /usr/share/dotnet/host/fxr/
COPY --from=dotnet8 /usr/share/dotnet/sdk/ /usr/share/dotnet/sdk/
COPY --from=dotnet8 /usr/share/dotnet/shared/ /usr/share/dotnet/shared/
COPY --from=dotnet8 /usr/share/dotnet/packs/ /usr/share/dotnet/packs/
COPY --from=dotnet8 /usr/share/dotnet/sdk-manifests/ /usr/share/dotnet/sdk-manifests/
COPY --from=dotnet8 /usr/share/dotnet/templates/ /usr/share/dotnet/templates/

RUN apt-get update && \
    DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends python3 && \
    useradd --create-home --shell /bin/bash learner

WORKDIR /workspace
COPY global.json ./
COPY examples/sample-app/ examples/sample-app/
RUN dotnet build examples/sample-app/FactoryLab.csproj
ENV PYTHONDONTWRITEBYTECODE=1
USER learner
CMD ["dotnet", "run", "--no-build", "--project", "examples/sample-app/FactoryLab.csproj"]
