#!/usr/bin/env bash

docker run --rm -it \
-v ./insightappsec:/opt/insightappsec \
openapitools/openapi-generator-cli:latest generate \
-g python  \
--package-name appsecapi \
--input-spec https://help.rapid7.com/insightappsec/en-us/api/v1/insightappsec-api-v1.json \
-o /opt/insightappsec
